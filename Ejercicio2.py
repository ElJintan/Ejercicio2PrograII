
class Utilidades:
    """Colección de métodos estáticos para operaciones comunes y curiosas."""

    @staticmethod
    def es_primo(n: int) -> bool:
        """Devuelve True si n es primo, False en caso contrario."""
        if n <= 1:
            return False
        if n <= 3:
            return True
        if n % 2 == 0 or n % 3 == 0:
            return False
        i = 5
        while i * i <= n:
            if n % i == 0 or n % (i + 2) == 0:
                return False
            i += 6
        return True

    @staticmethod
    def factorial(n: int) -> int:
        """Calcula el factorial de n (n!)."""
        if n < 0:
            raise ValueError("No existe el factorial de un número negativo (ni en multiversos).")
        resultado = 1
        for i in range(2, n + 1):
            resultado *= i
        return resultado

    @staticmethod
    def es_palindromo(cadena: str) -> bool:
        """Devuelve True si la cadena es un palíndromo, False en caso contrario."""
        texto = ''.join(c for c in cadena.lower() if c.isalnum())  # quita espacios y símbolos
        return texto == texto[::-1]

    @staticmethod
    def suma_digitos(n: int) -> int:
        """Suma los dígitos del número n."""
        return sum(int(digito) for digito in str(abs(n)))


# #Pruebas pruebitas probonas
if __name__ == "__main__":
    print(" Probando la clase Utilidades...\n")

    print("¿Es primo 7?:", Utilidades.es_primo(7))
    print("¿Es primo 10?:", Utilidades.es_primo(10))
    print("Factorial de 5:", Utilidades.factorial(5))
    print("¿'Anita lava la tina' es palíndromo?:", Utilidades.es_palindromo("Anita lava la tina"))
    print("Suma de dígitos de 12345:", Utilidades.suma_digitos(12345))

    print("\n Todas las pruebas ejecutadas correctamente.")
