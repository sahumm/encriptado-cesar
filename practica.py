mensajeSalida = str(input("mensaje: "))
n = int(input("Desplazamiento de letras para este mensaje: "))

mensajeASCII = [ord(c) for c in mensajeSalida]
mensajeEncriptado = [c + n for c in mensajeASCII]
mensajeDesencriptado = ''.join(chr(c) for c in mensajeEncriptado)

print(mensajeDesencriptado)