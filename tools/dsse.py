#!/usr/bin/env python3
"""Sign a statement with a local key, or verify one, as a DSSE envelope. Writes nothing to any public log.

usage: dsse.py sign   --key <private.pem> <statement.json>  > <envelope.json>
       dsse.py verify --key <public.pem>  <envelope.json> [validate.py options: --file, --related, --require-links]

The envelope is the standard one (https://github.com/secure-systems-lab/dsse): ECDSA P-256 over SHA-256 of the
pre-authentication encoding, the same form `cosign verify-blob-attestation --key` reads. Needs the `openssl` command.

A signature made this way proves only that the holder of the private key signed these exact bytes. It carries no
identity and no time: nothing outside the signer shows who holds the key or when it was used. A transparency log
(Sigstore) adds both, and is a separate, public and permanent step.
"""
import base64, json, os, subprocess, sys, tempfile

PAYLOAD_TYPE = "application/vnd.in-toto+json"


def pae(payload_type, body):
    t = payload_type.encode()
    return b"DSSEv1 %d %s %d %s" % (len(t), t, len(body), body)


def openssl(args, data):
    with tempfile.TemporaryDirectory() as d:
        msg = os.path.join(d, "msg")
        with open(msg, "wb") as f:
            f.write(data)
        return subprocess.run(["openssl", "dgst", "-sha256", *args, msg], capture_output=True)


def sign(key, path):
    with open(path, "rb") as f:
        body = f.read()
    json.loads(body)
    r = openssl(["-sign", key], pae(PAYLOAD_TYPE, body))
    if r.returncode:
        sys.exit(f"openssl could not sign: {r.stderr.decode().strip()}")
    env = {"payloadType": PAYLOAD_TYPE, "payload": base64.b64encode(body).decode(), "signatures": [{"sig": base64.b64encode(r.stdout).decode()}]}
    json.dump(env, sys.stdout)
    sys.stdout.write("\n")


def verified_payload(key, path):
    """The signed bytes, or None when no signature in the envelope verifies with this key."""
    with open(path, encoding="utf-8") as f:
        env = json.load(f)
    body = base64.b64decode(env["payload"])
    for s in env.get("signatures", []):
        with tempfile.NamedTemporaryFile() as sig:
            sig.write(base64.b64decode(s["sig"]))
            sig.flush()
            if openssl(["-verify", key, "-signature", sig.name], pae(env.get("payloadType", ""), body)).returncode == 0:
                return body if env.get("payloadType") == PAYLOAD_TYPE else None
    return None


def main(argv):
    if len(argv) < 5 or argv[1] not in ("sign", "verify") or argv[2] != "--key":
        sys.exit(__doc__)
    if argv[1] == "sign":
        return sign(argv[3], argv[4])
    body = verified_payload(argv[3], argv[4])
    if body is None:
        sys.exit("SIGNATURE INVALID: no signature in the envelope verifies with this key. Nothing else was checked.")
    print("signature valid: the holder of this key signed exactly these bytes (who holds the key, and when, is not shown)")
    with tempfile.NamedTemporaryFile(suffix=".json") as f:
        f.write(body)
        f.flush()
        here = os.path.dirname(os.path.abspath(__file__))
        sys.exit(subprocess.run([sys.executable, os.path.join(here, "validate.py"), f.name, *argv[5:]]).returncode)


if __name__ == "__main__":
    main(sys.argv)
