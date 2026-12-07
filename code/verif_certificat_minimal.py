# Minimal check of the certificate (Lemma "Certificate", Appendix A). Standard library only.
def T(z):
    return z // 2 if z % 2 == 0 else (3 * z + 1) // 2

e = []
for z in range(512):
    x = z
    for _ in range(8):
        x = T(x)
    e.append(1 - 2 * (x % 2))          # e_8(z) = (-1)^{T^8(z)}

a = []
for k in range(128):
    m = pow(3, k, 512)
    a.append(max(abs(sum(e[z] * e[(m * z + b) % 512] for z in range(512)))
                 for b in range(512)))
w = [12] + [3 if k % 2 else 4 + ((k & -k).bit_length() - 1)
            for k in range(1, 128)]
print(sum(w[k] * max(3 * a[k] - 512, 0) - max(512 - 3 * a[k], 0)
          for k in range(128)))        # prints -8988
