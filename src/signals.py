def make_symbols(mod, n, rng):
    if mod == "BPSK":
        pts = np.array([1, -1], dtype=complex)
    elif mod == "QPSK":
        pts = np.array([1+1j, -1+1j, -1-1j, 1-1j])
    elif mod == "16QAM":
        lv = np.array([-3, -1, 1, 3])
        pts = (lv[:, None] + 1j * lv[None, :]).ravel()
    else:
        raise ValueError(mod)
    pts = pts / np.sqrt(np.mean(np.abs(pts)**2))
    return rng.choice(pts, n)

def add_noise(y, snr_db, rng):
    p_noise = np.mean(np.abs(y)**2) / 10**(snr_db / 10)
    noise = np.sqrt(p_noise / 2) * (rng.standard_normal(len(y))
                                    + 1j * rng.standard_normal(len(y)))
    return y + noise

def make_burst(device, mod, n_sym, snr_db, rng):
    x = make_symbols(mod, n_sym, rng)
    y = apply_device(x, **device)
    h = np.exp(1j * rng.uniform(0, 2 * np.pi))
    y = add_noise(h * y, snr_db, rng)
    return x, y