import numpy as np

def simulate_em_harvesting(angle_deg, phase_diff_deg=90.0, v_0=12.8):
    """
    Simuliert die Auskopplung von elektromagnetischer Feldenergie im 4-Pol-Gitter
    in Abhängigkeit vom Ausrichtungswinkel θ (Nord-Süd = 0°) und der Phasendifferenz.
    """
    rad = np.radians(angle_deg)
    phi_rad = np.radians(phase_diff_deg)
    
    # Differenzsignal (N - S)
    v_diff = v_0 * np.cos(rad) * np.sin(phi_rad)
    
    # Isotropes Hintergrundrauschen (N + S + O + W)
    v_noise = 2.1
    
    # Signal-zu-Rausch-Verhältnis
    snr_db = 20.0 * np.log10(max(abs(v_diff), 1e-6) / v_noise)
    
    return {
        "winkel_deg": angle_deg,
        "v_differenz_mV": round(v_diff, 3),
        "v_rauschen_mV": v_noise,
        "snr_dB": round(snr_db, 2)
    }

if __name__ == "__main__":
    print("=== 4-Pol EM Field Harvesting Simulation ===")
    for a in [0, 15, 30, 45, 60, 75, 90]:
        res = simulate_em_harvesting(a)
        print(f"Winkel: {res['winkel_deg']:2d}° -> Differenzsignal: {res['v_differenz_mV']:6.3f} mV | SNR: {res['snr_dB']:6.2f} dB")
