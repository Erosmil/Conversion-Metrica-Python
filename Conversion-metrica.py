#paso 1 : Solicitar al usuario las medidas de la pieza dle mueble en cms

medida_en_cms = float(input("porfavor, ingresar las medidas de la pieza del mueble en cms: "))

#paso 2 : convertir las medidas de centimetros a pulgadas

medida_en_pulgadas = medida_en_cms / 2.54

# paso 3 : mostrar las medidas convertidas en pulgadas al usuario

print ("las medidas en pulgadas de la pieza ingresada son:" , medida_en_pulgadas)
