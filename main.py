class Employee:
    def __init__(self):
        print('Employee created.')
    def __del__(self):
        print('del called,Employee deleted')
job = Employee()
del job