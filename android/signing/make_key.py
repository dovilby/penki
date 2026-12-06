"""Sukuria programėlės pasirašymo raktą iš slaptos frazės (GitHub Secret APP_SIGNING_SEED).
Ta pati frazė visada duoda tą patį raktą ir sertifikatą, todėl telefonas naują versiją
įdiegia ant senos. Pati frazė saugoma tik GitHub nustatymuose, ne kode."""
import hashlib, os, sys, datetime
from cryptography import x509
from cryptography.x509.oid import NameOID
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives.serialization import pkcs12

seed = os.environ.get("APP_SIGNING_SEED", "")
if len(seed) < 12:
    sys.exit("Trūksta GitHub Secret APP_SIGNING_SEED (bent 12 simbolių).")

class Stream:
    def __init__(self, s):
        self.key = hashlib.sha256(("uzduotys-raktas|" + s).encode()).digest(); self.n = 0
    def bits(self, k):
        out = b""
        while len(out) * 8 < k:
            self.n += 1
            out += hashlib.sha256(self.key + self.n.to_bytes(8, "big")).digest()
        return int.from_bytes(out, "big") >> (len(out) * 8 - k)

def probable_prime(n, st):
    if n % 2 == 0: return n == 2
    for p in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0: return n == p
    d, r = n - 1, 0
    while d % 2 == 0: d //= 2; r += 1
    for _ in range(48):
        a = 2 + st.bits(64) % (n - 3)
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(r - 1):
            x = pow(x, 2, n)
            if x == n - 1: break
        else:
            return False
    return True

def prime(st, bits, e):
    while True:
        c = st.bits(bits) | (3 << (bits - 2)) | 1
        if (c - 1) % e and probable_prime(c, st):
            return c

st = Stream(seed); e = 65537
p = prime(st, 1024, e); q = prime(st, 1024, e)
while q == p: q = prime(st, 1024, e)
if p < q: p, q = q, p
d = pow(e, -1, (p - 1) * (q - 1))
key = rsa.RSAPrivateNumbers(p, q, d, d % (p - 1), d % (q - 1), pow(q, -1, p),
                            rsa.RSAPublicNumbers(e, p * q)).private_key()
name = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, "Uzduotys"),
                  x509.NameAttribute(NameOID.COUNTRY_NAME, "LT")])
cert = (x509.CertificateBuilder().subject_name(name).issuer_name(name)
        .public_key(key.public_key()).serial_number(20260101)
        .not_valid_before(datetime.datetime(2026, 1, 1, tzinfo=datetime.timezone.utc))
        .not_valid_after(datetime.datetime(2076, 1, 1, tzinfo=datetime.timezone.utc))
        .sign(key, hashes.SHA256()))
out = sys.argv[1] if len(sys.argv) > 1 else "release.p12"
with open(out, "wb") as f:
    f.write(pkcs12.serialize_key_and_certificates(b"uzduotys", key, cert, None,
            serialization.BestAvailableEncryption(b"uzduotys-programele")))
print("Sertifikato SHA-256:", cert.fingerprint(hashes.SHA256()).hex(":"))
