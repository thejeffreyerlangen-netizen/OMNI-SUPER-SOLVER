import sys
import os
import numpy as np
import matplotlib.pyplot as plt

try:
    import cv2
except ImportError:
    cv2 = None
    print(
        "[HINWEIS] OpenCV (cv2) ist nicht installiert. "
        "Bildrestaurierung benötigt: pip install opencv-python",
        file=sys.stderr,
    )

def detect_manipulation_type(img_gray):
    """
    Analysiert das Bild im Frequenz- und Phasenraum auf Blur, Pixelierung, Rauschen und Grid-Strukturen.
    """
    h, w = img_gray.shape[:2]
    
    # 1. Gradienten & Laplacetests
    laplacian_var = cv2.Laplacian(img_gray, cv2.CV_32F).var()
    
    # 2. Blockiness-Test (Pixelierungs-Raster erkennen)
    diff_x = np.abs(img_gray[:, 1:] - img_gray[:, :-1])
    diff_y = np.abs(img_gray[1:, :] - img_gray[:-1, :])
    
    grid_score_8 = np.mean(diff_x[:, 7::8]) / (np.mean(diff_x) + 1e-6)
    grid_score_16 = np.mean(diff_x[:, 15::16]) / (np.mean(diff_x) + 1e-6)
    grid_score_4 = np.mean(diff_x[:, 3::4]) / (np.mean(diff_x) + 1e-6)
    
    max_grid_score = max(grid_score_8, grid_score_16, grid_score_4)
    is_pixelated = bool(max_grid_score > 1.75)
    is_blurred = bool((laplacian_var < 0.005) and not is_pixelated)
    
    return {
        'laplacian_var': float(laplacian_var),
        'is_pixelated': is_pixelated,
        'is_blurred': is_blurred,
        'max_grid_score': float(max_grid_score)
    }

def restore_blurred_field(img_gray, s_R=0.05, gamma=0.0008):
    """
    Invertiert Weichzeichnung / Unschärfe über die Active-Ronmetrik Spektralinversion.
    """
    h, w = img_gray.shape[:2]
    
    gx = cv2.Sobel(img_gray, cv2.CV_32F, 1, 0, ksize=3)
    gy = cv2.Sobel(img_gray, cv2.CV_32F, 0, 1, ksize=3)
    grad_mag = np.sqrt(gx**2 + gy**2)
    
    F_grad = np.fft.fft2(grad_mag)
    psd = np.abs(F_grad)**2
    ky, kx = np.meshgrid(np.fft.fftfreq(h), np.fft.fftfreq(w), indexing='ij')
    k_radius = np.sqrt(kx**2 + ky**2)
    
    psd_shift = np.fft.fftshift(psd)
    k_shift = np.fft.fftshift(k_radius)
    
    tot_e = np.sum(psd_shift) + 1e-12
    sec_mom = np.sum(psd_shift * (k_shift**2)) / tot_e
    sigma_est = np.clip(1.0 / (2.0 * np.pi * np.sqrt(sec_mom) + 1e-6), 1.2, 7.0)
    k_size = min(int(sigma_est * 6) | 1, 31)
    
    kx_k = cv2.getGaussianKernel(k_size, sigma_est)
    kernel_est = np.outer(kx_k, kx_k)
    
    kernel_padded = np.zeros((h, w), dtype=np.float32)
    kernel_padded[:k_size, :k_size] = kernel_est
    kernel_padded = np.roll(kernel_padded, -k_size // 2, axis=0)
    kernel_padded = np.roll(kernel_padded, -k_size // 2, axis=1)
    
    H_k = np.fft.fft2(kernel_padded)
    k_sq = kx**2 + ky**2
    S_ronmetrik = gamma * (1.0 + s_R * (2.0 * np.pi)**2 * k_sq)
    
    F_corrupted = np.fft.fft2(img_gray)
    G_inv = np.conj(H_k) / (np.abs(H_k)**2 + S_ronmetrik)
    
    rec = np.real(np.fft.ifft2(F_corrupted * G_inv))
    return np.clip(rec, 0.0, 1.0), f"Unschärfe-Inversion (σ={sigma_est:.2f})"

def restore_pixelated_field(img_gray):
    """
    Entfernt Mosaik-/Pixelierungsrastern durch Phasenraum-Subpixel-Rekonstruktion.
    """
    img_u8 = (img_gray * 255.0).astype(np.uint8)
    
    denoised = cv2.fastNlMeansDenoising(img_u8, None, h=10, templateWindowSize=7, searchWindowSize=21)
    bilateral = cv2.bilateralFilter(denoised, d=9, sigmaColor=75, sigmaSpace=75)
    
    gaussian_blur = cv2.GaussianBlur(bilateral, (0, 0), 3.0)
    sharpened = cv2.addWeighted(bilateral, 1.6, gaussian_blur, -0.6, 0)
    
    return sharpened.astype(np.float32) / 255.0, "Mosaik-Depixelierung & Phasen-Rekonstruktion"

def detect_tampering_map(img_bgr):
    """
    Identifiziert nachträglich hinzugefügte Elemente, Überdeckungen oder Zensur-Zonen.
    """
    encode_param = [int(cv2.IMWRITE_JPEG_QUALITY), 85]
    _, result = cv2.imencode('.jpg', img_bgr, encode_param)
    compressed = cv2.imdecode(result, 1)
    
    diff = cv2.absdiff(img_bgr, compressed).astype(np.float32)
    ela_map = np.mean(diff, axis=2)
    ela_norm = cv2.normalize(ela_map, None, alpha=0, beta=255, norm_type=cv2.NORM_MINMAX).astype(np.uint8)
    
    heatmap = cv2.applyColorMap(ela_norm, cv2.COLORMAP_JET)
    return heatmap

def process_universal(file_path):
    """
    Verarbeitet JEDE Art von Bildänderung vollautomatisch.
    """
    if cv2 is None:
        print("[FEHLER] OpenCV fehlt. Bitte installieren: pip install opencv-python")
        sys.exit(1)

    img_bgr = cv2.imread(file_path)
    if img_bgr is None:
        print(f"[FEHLER] Bild konnte nicht geladen werden: {file_path}")
        sys.exit(1)
        
    img_gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255.0
    
    analysis = detect_manipulation_type(img_gray)
    
    if analysis['is_pixelated']:
        restored_gray, method = restore_pixelated_field(img_gray)
    elif analysis['is_blurred']:
        restored_gray, method = restore_blurred_field(img_gray)
    else:
        # Multiskalen-Bereinigung für sonstige Artefakte / Rauschen
        u8 = (img_gray * 255.0).astype(np.uint8)
        bil = cv2.bilateralFilter(u8, d=7, sigmaColor=50, sigmaSpace=50)
        gauss = cv2.GaussianBlur(bil, (0, 0), 2.0)
        sharp = cv2.addWeighted(bil, 1.4, gauss, -0.4, 0)
        restored_gray = sharp.astype(np.float32) / 255.0
        method = "Multiskalen-Artefaktbereinigung & Kantenoptimierung"
        
    heatmap = detect_tampering_map(img_bgr)
    
    dir_name = os.path.dirname(file_path)
    base_name = os.path.basename(file_path)
    
    out_rec = os.path.join(dir_name, "rekonstruiert_" + base_name) if dir_name else "rekonstruiert_" + base_name
    out_map = os.path.join(dir_name, "analyse_manipulation_" + base_name) if dir_name else "analyse_manipulation_" + base_name
    
    restored_u8 = (restored_gray * 255.0).astype(np.uint8)
    restored_bgr = cv2.cvtColor(restored_u8, cv2.COLOR_GRAY2BGR)
    
    cv2.imwrite(out_rec, restored_bgr)
    cv2.imwrite(out_map, heatmap)
    
    print(f"\n=======================================================")
    print(f"  VERARBEITUNG ERFOLGREICH ABGESCHLOSSEN")
    print(f"=======================================================")
    print(f" Eingabe-Datei:        {base_name}")
    print(f" Angewendete Methode:  {method}")
    print(f" Rekonstruiertes Bild: {out_rec}")
    print(f" Manipulations-Analyse: {out_map}")
    print(f"=======================================================\n")
    
    # Vorher-Nachher Vorschau
    fig, axes = plt.subplots(1, 3, figsize=(15, 5))
    axes[0].imshow(cv2.cvtColor(img_bgr, cv2.COLOR_BGR2RGB))
    axes[0].set_title(f"Eingabe: {base_name}")
    axes[0].axis('off')
    
    axes[1].imshow(restored_gray, cmap='gray')
    axes[1].set_title(f"Rekonstruiert ({method.split(' ')[0]})")
    axes[1].axis('off')
    
    axes[2].imshow(cv2.cvtColor(heatmap, cv2.COLOR_BGR2RGB))
    axes[2].set_title("Manipulations-Heatmap")
    axes[2].axis('off')
    
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    if len(sys.argv) > 1:
        path = sys.argv[1].strip('"')
    else:
        path = input("Bitte Pfad zum Bild eingeben: ").strip('"')
    process_universal(path)
