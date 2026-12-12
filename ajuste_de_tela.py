import subprocess
import sys
from pathlib import Path

from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QDoubleSpinBox, QPushButton, QCheckBox,
)

EFEITO = "kwin6_effect_ajustetela"
BASE = Path(__file__).resolve().parent
PASTA = BASE / EFEITO
MAIN_JS = PASTA / "contents" / "code" / "main.js"
MODELO = BASE / "modelo" / "main.js.modelo"

app = QApplication(sys.argv)

janela = QWidget()
janela.setWindowTitle("Ajuste de Tela")
janela.resize(340, 260)
layout = QVBoxLayout(janela)

campos = {}

def criar_campo(nome):
    linha = QHBoxLayout()
    rotulo = QLabel(nome)
    campo = QDoubleSpinBox()
    campo.setRange(0.0, 5.0)
    campo.setSingleStep(0.1)
    campo.setDecimals(2)
    campo.setValue(1.0)
    linha.addWidget(rotulo)
    linha.addWidget(campo)
    layout.addLayout(linha)
    campos[nome] = campo

for nome in ["Saturação", "Brilho"]:
    criar_campo(nome)

campos["Brilho"].setMinimum(0.1)

desligar_ao_fechar = QCheckBox("Desligar o efeito ao fechar o app")
desligar_ao_fechar.setChecked(True)
layout.addWidget(desligar_ao_fechar)

status = QLabel("Pronto.")
layout.addWidget(status)

def kwin(acao):
    resultado = subprocess.run(
        ["qdbus6", "org.kde.KWin", "/Effects",
         f"org.kde.kwin.Effects.{acao}", EFEITO],
        capture_output=True, text=True,
    )
    return resultado.stdout.strip()

def aplicar():
    saturacao = campos["Saturação"].value()
    brilho = campos["Brilho"].value()

    modelo = MODELO.read_text()
    if "__SATURACAO__" not in modelo or "__BRILHO__" not in modelo:
        status.setText("Erro: o modelo não tem os marcadores.")
        return

    kwin("unloadEffect")

    codigo = modelo.replace("__SATURACAO__", f"{saturacao:.2f}")
    codigo = codigo.replace("__BRILHO__", f"{brilho:.2f}")
    MAIN_JS.write_text(codigo)

    subprocess.run(
        ["kpackagetool6", "--type", "KWin/Effect", "--upgrade", str(PASTA)],
        capture_output=True,
    )

    if kwin("loadEffect") == "true":
        status.setText(f"Aplicado: saturação {saturacao:.2f}, brilho {brilho:.2f}.")
    else:
        status.setText("Erro ao carregar o efeito.")

def desligar():
    kwin("unloadEffect")
    status.setText("Efeito desligado.")

def resetar():
    for campo in campos.values():
        campo.setValue(1.0)
    desligar()

botao_aplicar = QPushButton("Aplicar")
botao_aplicar.clicked.connect(aplicar)
botao_desligar = QPushButton("Desligar efeito")
botao_desligar.clicked.connect(desligar)
botao_resetar = QPushButton("Resetar tudo")
botao_resetar.clicked.connect(resetar)

layout.addWidget(botao_aplicar)
layout.addWidget(botao_desligar)
layout.addWidget(botao_resetar)

def ao_fechar():
    if desligar_ao_fechar.isChecked():
        kwin("unloadEffect")

app.aboutToQuit.connect(ao_fechar)

janela.show()
sys.exit(app.exec())