# AutoText

## Descripcion
AutoText es un script de automatizacion en Python que permite escribir texto automaticamente y presionar la tecla Enter de forma repetida.

El programa funciona de la siguiente manera:
1. Solicita al usuario la cantidad de mensajes a enviar.
2. Solicita el texto del mensaje.
3. Muestra una cuenta regresiva para preparar el envio y le de tiempo al usuario de ubicarse donde enviara los mensajes.
4. Envia automaticamente los mensajes escribiendolos y presionando Enter.

Esta disenado con fines educativos y de automatizacion basica, demostrando el uso de PyAutoGUI para controlar el teclado.

---

## Tecnologias
- Python3
- PyAutoGUI

---

## Instalacion


### Instalar dependencias necesarias
```bash
sudo apt install python3-tk scrot -y
```

### Linux
```bash
git clone git@github.com:jesus-almeida/AutoText.git
cd AutoText
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

---

### Windows
```bash
git clone https://github.com/jesus-almeida/AutoText.git
cd AutoText
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

---

### MacOS
```bash
git clone https://github.com/jesus-almeida/AutoText.git
cd AutoText
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

---

## Uso
Ejecuta el script con:
```bash
python main.py
```
Sigue las instrucciones en pantalla.

## Nota
- Este programa contrala el teclado automaticamente.
- Puede interferir en el uso normal del sistema.
- Usa este programa con responsabilidad.
- Para detenerlo rapidamente, mueve el mouse a una esquina de la pantalla (fail-safe de PyAutoGUI).
