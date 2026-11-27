import tkinter as tk
import math
import math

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