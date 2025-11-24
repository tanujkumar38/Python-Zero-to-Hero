import dis

def my_circuit():
    a=10
    b=20
    result = a+b
    return result

print("---Python Internal assembly instructions---")
dis.dis(my_circuit)