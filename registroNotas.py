notasEstudiante = [3.0,3.0,3.0]
sumaNotasEstudiante = sum(notasEstudiante)
cantidadNotasEstudiante = len(notasEstudiante)
notaFinalEstudiante = sumaNotasEstudiante / cantidadNotasEstudiante
print(f"La nota final es: {notaFinalEstudiante:.1f}", end=" ")
print("Aprobado" if notaFinalEstudiante >= 3.0 else "Reprobado")
print("Estudiante: Ana")
