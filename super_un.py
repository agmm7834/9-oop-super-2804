# Python OOP (Meros, Atribut, Method) Mashqlar

## 1-masala

### Talab:
class Inson:
    def __init__(self, ism, yosh):
        ...

    def malumot(self):
        ...

class Talaba(Inson):
    def __init__(self, ism, yosh, universitet):
        super().__init__(...)
        ...

    def malumot(self):
        super().malumot()
        ...

### Test:
t = Talaba("Ali", 20, "TATU")
t.malumot()

### Output:
Ism: Ali  
Yosh: 20  
Universitet: TATU  

---

## 2-masala

### Talab:
class Hayvon:
    def __init__(self, nomi):
        ...

    def ovoz(self):
        print("Noma'lum ovoz")

class It(Hayvon):
    def __init__(self, nomi, zoti):
        super().__init__(...)
        ...

    def ovoz(self):
        print(f"Nomi: {self.nomi}")
        print(f"Zoti: {self.zoti}")
        print("Vov-vov")

### Test:
i = It("Rex", "Ovchi")
i.ovoz()

### Output:
Nomi: Rex  
Zoti: Ovchi  
Vov-vov  

---

## 3-masala

### Talab:
class Transport:
    def __init__(self, nomi, tezlik):
        ...

    def info(self):
        ...

class Mashina(Transport):
    def __init__(self, nomi, tezlik, yoqilgi):
        super().__init__(...)
        ...

    def info(self):
        super().info()
        ...

### Test:
m = Mashina("Cobalt", 180, "benzin")
m.info()

### Output:
Nomi: Cobalt  
Tezlik: 180  
Yoqilgi: benzin  

---

## 4-masala

### Talab:
class Xodim:
    def __init__(self, ism, maosh):
        ...

    def info(self):
        ...

class Dasturchi(Xodim):
    def __init__(self, ism, maosh, til):
        super().__init__(...)
        ...

    def info(self):
        super().info()
        ...

### Test:
d = Dasturchi("Aziz", 500, "Python")
d.info()

### Output:
Ism: Aziz  
Maosh: 500  
Til: Python  

---

## 5-masala

### Talab:
class Telefon:
    def __init__(self, model):
        ...

    def info(self):
        ...

class Smartfon(Telefon):
    def __init__(self, model, xotira):
        super().__init__(...)
        ...

    def info(self):
        super().info()
        ...

### Test:
s = Smartfon("iPhone", "256GB")
s.info()

### Output:
Model: iPhone  
Xotira: 256GB  

---

## 6-masala

### Talab:
class Shaxs:
    def __init__(self, ism):
        ...

    def salom(self):
        ...

class Oqituvchi(Shaxs):
    def __init__(self, ism, fan):
        super().__init__(...)
        ...

    def salom(self):
        super().salom()
        ...

### Test:
o = Oqituvchi("Dilnoza", "Matematika")
o.salom()

### Output:
Salom, men Dilnoza  
Fan: Matematika  

---

## 7-masala

### Talab:
class Kitob:
    def __init__(self, nomi):
        ...

    def info(self):
        ...

class Darslik(Kitob):
    def __init__(self, nomi, fan):
        super().__init__(...)
        ...

    def info(self):
        super().info()
        ...

### Test:
d = Darslik("Algebra", "Matematika")
d.info()

### Output:
Kitob: Algebra  
Fan: Matematika  

---

## 8-masala

### Talab:
class Avto:
    def __init__(self, nomi):
        ...

    def yurish(self):
        ...

class ElektroAvto(Avto):
    def __init__(self, nomi, quvvat):
        super().__init__(...)
        ...

    def yurish(self):
        super().yurish()
        ...

### Test:
e = ElektroAvto("Tesla", "100kW")
e.yurish()

### Output:
Avto: Tesla  
Quvvat: 100kW  

---

## 9-masala

### Talab:
class Kompyuter:
    def __init__(self, cpu):
        ...

    def info(self):
        ...

class Noutbuk(Kompyuter):
    def __init__(self, cpu, batareya):
        super().__init__(...)
        ...

    def info(self):
        super().info()
        ...

### Test:
n = Noutbuk("i7", "5 soat")
n.info()

### Output:
CPU: i7  
Batareya: 5 soat  

---

## 10-masala

### Talab:
class Oyinchi:
    def __init__(self, ism):
        ...

    def info(self):
        ...

class ProOyinchi(Oyinchi):
    def __init__(self, ism, reyting):
        super().__init__(...)
        ...

    def info(self):
        super().info()
        ...

### Test:
p = ProOyinchi("Ali", 2500)
p.info()

### Output:
Ism: Ali  
Reyting: 2500  

---
