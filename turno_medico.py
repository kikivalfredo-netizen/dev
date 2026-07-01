def agregar_turno(agenda):
    nombre = input("Ingrese el nombre del paciente: ")
    hora = input("Ingrese la hora del turno: ")
    agenda.append(
        {
            "nombre": nombre,
            "hora": hora,
        }
    )

def mostrar_turnos(agenda):
    if agenda:
        print("Turnos agregados:")
    else:
        print("no hay turnos agendados")
    for turno in agenda:
        print("lista de turnos")
        print(f" - {turno['nombre']}: {turno['hora']}")
    
agenda = [
    {"nombre" : "kiara",  "hora" : "16:30" },
    {"nombre" : "lucas","hora" : "17:30"}
]

while True:
    opc = input("¿que desea hacer?\n1- mostrar turnos\n2- agregar turno\n")
    if opc.isdigit() and int (opc) == 1:
        mostrar_turnos(agenda)
    if opc.isdigit() and int(opc) == 2:
        agregar_turno(agenda)