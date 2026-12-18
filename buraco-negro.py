import tkinter as tk
import math
import time

def construir_paleta(tema):
    pr = list(range(256))
    pg = list(range(256))
    pb = list(range(256))
    for i in range(256):
        t = i / 255.0
        if tema == "interstellar":
            if t < 0.22:
                f = t / 0.22
                r, g, b = int(20 + 160 * f), int(3 + 14 * f), int(2 + 6 * f)
            elif t < 0.50:
                f = (t - 0.22) / 0.28
                r, g, b = int(180 + 75 * f), int(17 + 115 * f), int(8 + 25 * f)
            elif t < 0.80:
                f = (t - 0.50) / 0.50
                r, g, b = 255, int(132 + 110 * f), int(33 + 150 * f)
            else:
                f = (t - 0.80) / 0.20
                r, g, b = int(255 - 15 * f), int(242 + 13 * f), int(183 + 72 * f)
        elif tema == "quasar":
            if t < 0.25:
                f = t / 0.25
                r, g, b = int(5 + 15 * f), int(15 + 65 * f), int(45 + 155 * f)
            elif t < 0.60:
                f = (t - 0.25) / 0.35
                r, g, b = int(20 + 80 * f), int(80 + 135 * f), int(200 + 55 * f)
            else:
                f = (t - 0.60) / 0.40
                r, g, b = int(100 + 155 * f), int(215 + 40 * f), 255
        elif tema == "eht":
            if t < 0.35:
                f = t / 0.35
                r, g, b = int(35 + 155 * f), int(2 + 8 * f), 0
            elif t < 0.72:
                f = (t - 0.35) / 0.37
                r, g, b = int(190 + 65 * f), int(10 + 95 * f), int(12 * f)
            else:
                f = (t - 0.72) / 0.28
                r, g, b = 255, int(105 + 135 * f), int(12 + 130 * f)
        else:
            if t < 0.30:
                f = t / 0.30
                r, g, b = int(25 + 85 * f), int(4 + 12 * f), int(40 + 130 * f)
            elif t < 0.68:
                f = (t - 0.30) / 0.38
                r, g, b = int(110 + 115 * f), int(16 + 75 * f), int(170 + 85 * f)
            else:
                f = (t - 0.68) / 0.32
                r, g, b = int(225 + 30 * f), int(91 + 155 * f), 255
        pr[i], pg[i], pb[i] = r, g, b
    return pr, pg, pb

TEMAS_PALETAS = {
    "interstellar": construir_paleta("interstellar"),
    "quasar": construir_paleta("quasar"),
    "eht": construir_paleta("eht"),
    "raiox": construir_paleta("raiox")
}

LUT_TAM = 4096
LUT_MASC = LUT_TAM - 1
RAD_PARA_LUT = LUT_TAM / (2.0 * math.pi)
LUT_SIN = [math.sin(i * 2.0 * math.pi / LUT_TAM) for i in range(LUT_TAM)]

CEU_W = 256
CEU_H = 128
MAPA_CEU = [(3, 5, 11)] * (CEU_W * CEU_H)

CORES_ESTRELAS = (
    (255, 255, 255),
    (175, 215, 255),
    (255, 225, 175),
    (255, 175, 130),
    (135, 155, 195)
)

for cy in range(CEU_H):
    ny = (cy / (CEU_H - 1)) * 2.0 - 1.0
    for cx in range (CEU_W):
        ang = (cx / CEU_W) * 2.0 * math.pi
        nx = math.cos(ang)
        nz = math.sin(ang)
        gal = nx * 0.32 + ny * 0.86 + nz * 0.39
        nebulosa = max(0.0, 1.0 - abs(gal) * 4.2)
        bg_r = int(3 + nebulosa * 14)
        bg_g = int(5 + nebulosa * 18)
        bg_b = int(11 + nebulosa * 32)

        idx = cy * CEU_W + cx
        h = (idx * 73856093) ^ ((idx >> 4) * 19349663)
        h = ((h ^ (h >> 13)) * 1274126177) & 0xFFFFFFFF
        limiar = 82000000 if nebulosa > 0.2 else 82000000
        if h < limiar: 
            MAPA_CEU[idx] = CORES_ESTRELAS[h % 5]
        else:
            MAPA_CEU[idx] = (bg_r, bg_g, bg_b)

def gerar_buffer_overdrive(
    larg, alt, yaw, pitch, roll, dist_cam, rot_disco,
    massa_bh, spin_kerr, fator_doppler, vel_nave, fov,
    pal_r, pal_g, pal_b, mostrar_jatos, mostrar_grade, buf
):
    sin = math.sin
    cos = math.cos
    sqrt = math.sqrt
    atan2 = math.atan2
    PI = math.pi
    INV_DOIS_PI = 1.0 / (2.0 * PI)
    lut_sin = LUT_SIN
    lut_masc = LUT_MASC
    rad_lut = RAD_PARA_LUT
    ceu = MAPA_CEU

    sen_y, cos_y = sin(yaw), cos(yaw)
    sen_p, cos_p = sin(pitch), cos(pitch)
    sen_r, cos_r = sin(roll), cos(roll)

    inv_m = 1.0 / max(0.2, massa_bh)
    d_cam = dist_cam * inv_m

    cam_x = d_cam * cos_p * sen_y
    cam_y = d_cam * sen_p
    cam_z = d_cam * cos_p * cos_y

    fx, fy, fz = -cos_p * sen_y, -sen_p, -cos_p * cos_y
    rx0, ry0, rz0 = cos_y, 0.0, -sen_y
    ux0 = ry0 * fz - rz0 * fy
    uy0 = rz0 * fx - rx0 * fz
    uz0 = rx0 * fy - ry0 * fx

    rx = rx0 * cos_r + ux0 * sen_r
    ry = ry0 * cos_r + uy0 * sen_r
    rz = rz0 * cos_r + uz0 * sen_r

    ux = ux0 * cos_r - rx0 * sen_r
    uy = uy0 * cos_r - ry0 * sen_r
    uz = uz0 * cos_r - rz0 * sen_r

    fov_efetivo = fov * (1.0 - vel_nave * 0.45)

    r_in = 1.55 - spin_kerr * 0.48
    r_out = 5.15
    inv_larg_disco = 1.0 / (r_out - r_in)
    desloc_kerr = spin_kerr * 0.42

    inv_lang = 2.0 / larg
    inv_alt = 2.0 / alt
    aspecto = larg / alt
    pos = 0

    for py in range(alt):
        ndc_y = (1.0 - (py + 0.5) * inv_alt) * fov_efetivo
        base_x = fx + ux * ndc_y
        base_y = fy + uy * ndc_y
        base_z = fz + uz * ndc_y

        for px in range(larg):
            ndc_x = ((px + 0.5) * inv_lang - 1.0) * aspecto * fov_efetivo

            dx = base_x + rx * ndc_x
            dy = base_y + ry * ndc_x
            dz = base_z + rz * ndc_x

            inv_d = 1.0 / sqrt(dx * dx + dy * dy + dz * dz)
            vx = dx * inv_d
            vy = dy * inv_d
            vz = dz * inv_d

            hx = cam_y * vz - cam_z * vy
            hy = cam_z * vx - cam_x * vz
            hz = cam_x * vy - cam_y * vx
            b2 = hx * hx + hy * hy + hz * hz
            b = sqrt(b2)

            t_aprox = -(cam_x * vx + cam_y * vy + cam_z * vz)
            b_crit2 = 6.75 - spin_kerr * 1.35 + (ndc_x * desloc_kerr * 2.2)

            inv_b = 1.0 / (b + 0.001)
            defl = (2.0 + spin_kerr * 0.35) * inv_b + 4.62 * (inv_b * inv_b)

            nx, ny, nz = hx * inv_b, hy * inv_b, hz * inv_b
            px_u = ny * vz - nz * vy
            py_u = nz * vx - nx * vz
            pz_u = nx * vy - ny * vx

            idx_d = int(defl * rad_lut) & lut_masc
            sen_d = lut_sin[idx_d]
            cos_d = lut_sin[(idx_d + 1024) & lut_masc]

            vfx = vx * cos_d + px_u * sen_d
            vfy = vy * cos_d + py_u * sen_d
            vfz = vz * cos_d + pz_u * sen_d

            luz_total = 0.0
            jato_nucleo = 0.0
            jato_bainha = 0.0
            grade_brilho = 0.0
            capturado = (b2 <= b_crit2) and (t_aprox > 0.0)

            if mostrar_jatos:
                denom_eixo = vx * vx + vz * vz
                if denom_eixo > 0.0001:
                    t_eixo = -(cam_x * vx + cam_z * vz) / denom_eixo
                    if t_eixo > 0.0:
                        jx = cam_x + vx * t_eixo
                        jy = cam_y + vy * t_eixo
                        jz = cam_z + vz * t_eixo
                        alt_y = abs(jy)

                        if 1.15 < alt_y < 14.0 and not (capturado and t_eixo > t_aprox):
                            dist_eixo = sqrt(jx * jx + jz * jz)
                            raio_jato = 0.14 + (alt_y ** 0.72) * 0.11
                            if dist_eixo < raio_jato:
                                norm = 1.0 - (dist_eixo / raio_jato)
                                atenuacao_alt = 1.0 - (alt_y - 1.15) / 12.85
                                atenuacao_alt *= atenuacao_alt

                                fase1 = alt_y * 2.4 + rot_disco * 5.0
                                fase2 = alt_y * 5.5 + rot_disco * 9.0
                