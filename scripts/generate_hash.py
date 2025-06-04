#!/usr/bin/env python3

import hashlib
import csv
from Crypto.Hash import MD4


def generate_hash(samples):

    results = []

    for password in samples:
        # MD5
        md5_hash = hashlib.md5(password.encode()).hexdigest()
        results.append((md5_hash, 'MD5'))

        # SHA-1
        sha1_hash = hashlib.sha1(password.encode()).hexdigest()
        results.append((sha1_hash, 'SHA-1'))

        # SHA-256
        sha256_hash = hashlib.sha256(password.encode()).hexdigest()
        results.append((sha256_hash, 'SHA-256'))

        # SHA-512
        sha512_hash = hashlib.sha512(password.encode()).hexdigest()
        results.append((sha512_hash, 'SHA-512'))

        # NTLM
        ntlm_hash = MD4.new(password.encode('utf-16le')).hexdigest()
        results.append((ntlm_hash, 'NTLM'))

    return results


if __name__ == "__main__":
    with open("../data/darkweb2017_top-10000.txt", "r") as file:
        sample_passwords = file.readlines()
    hashes = generate_hash(sample_passwords)

    with open("../data/hashes_dataset.csv", "w", newline="") as csvfile:
        csv_writer = csv.writer(csvfile)
        csv_writer.writerow(['hash', 'algorithm'])  # header row
        csv_writer.writerows(hashes)

    print("Hashes saved to hashes_dataset.csv")
