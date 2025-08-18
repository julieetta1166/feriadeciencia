import java.time.LocalDate

// ===== 1) Clase Alimento con getters/setters =====
class Alimento(
    private var valor: Int,
    private var nombre: String,
    private var color: String,
    private var gusto: String,
    private var vencimiento: LocalDate,
    private var cantidad: Int
) {
    // getters
    fun getValor(): Int = valor
    fun getNombre(): String = nombre
    fun getColor(): String = color
    fun getGusto(): String = gusto
    fun getVencimiento(): LocalDate = vencimiento
    fun getCantidad(): Int = cantidad

    // setters
    fun setValor(v: Int) { valor = v }
    fun setNombre(n: String) { nombre = n }
    fun setColor(c: String) { color = c }
    fun setGusto(g: String) { gusto = g }
    fun setVencimiento(f: LocalDate) { vencimiento = f }
    fun setCantidad(cant: Int) { cantidad = cant }

    override fun toString(): String =
        "Alimento(valor=$valor, nombre='$nombre', color='$color', gusto='$gusto', " +
        "vencimiento=$vencimiento, cantidad=$cantidad)"
}

// ===== 2) Operaciones con herencia (+, -, *, /) =====
open class Operaciones(
    private var num1: Int = 0,
    private var num2: Int = 0
) {
    protected var resultado: Int = 0

    // setters & getters pedidos
    fun setNumero1(n: Int) { num1 = n }
    fun setNumero2(n: Int) { num2 = n }
    fun getNumero1(): Int = num1
    fun getNumero2(): Int = num2
    fun getResultado(): Int = resultado

    open fun calcular(): Int = 0
}

class Sumar(num1: Int = 0, num2: Int = 0) : Operaciones(num1, num2) {
    override fun calcular(): Int {
        resultado = getNumero1() + getNumero2()
        println("Suma: $getNumero1 + $getNumero2 = $resultado")
        return resultado
    }
}

class Restar(num1: Int = 0, num2: Int = 0) : Operaciones(num1, num2) {
    override fun calcular(): Int {
        resultado = getNumero1() - getNumero2()
        println("Resta: $getNumero1 - $getNumero2 = $resultado")
        return resultado
    }
}

class Multiplicar(num1: Int = 0, num2: Int = 0) : Operaciones(num1, num2) {
    override fun calcular(): Int {
        resultado = getNumero1() * getNumero2()
        println("Multiplicación: $getNumero1 * $getNumero2 = $resultado")
        return resultado
    }
}

class Dividir(num1: Int = 0, num2: Int = 1) : Operaciones(num1, num2) {
    override fun calcular(): Int {
        require(getNumero2() != 0) { "No se puede dividir por cero" }
        resultado = getNumero1() / getNumero2()
        println("División: $getNumero1 / $getNumero2 = $resultado")
        return resultado
    }
}

// ===== 3) Polimorfismo: Animal / Perro / Gato =====
open class Animal {
    open fun hacerSonido() { println("Sonido genérico") }
}

class Perro : Animal() {
    override fun hacerSonido() { println("Guau") }
}

class Gato : Animal() {
    override fun hacerSonido() { println("Miau") }
}

fun reproducirSonido(animal: Animal) {
    animal.hacerSonido()
}

// ===== main: probar todo =====
fun main() {
    // (1) Alimento (usé la fecha 17/11/2026 como en tu apunte)
    val alimento = Alimento(
        valor = 20,
        nombre = "Fideos",
        color = "Verde",
        gusto = "Salado",
        vencimiento = LocalDate.of(2026, 11, 17),
        cantidad = 3
    )
    println(alimento)
    // ejemplo de setters:
    alimento.setCantidad(5)
    println("Cantidad actualizada: ${alimento.getCantidad()}")

    println("-----")

    // (2) Operaciones
    val suma = Sumar()
    suma.setNumero1(5)
    suma.setNumero2(2)
    suma.calcular()

    val resta = Restar()
    resta.setNumero1(10)
    resta.setNumero2(6)
    resta.calcular()

    val mult = Multiplicar()
    mult.setNumero1(4)
    mult.setNumero2(3)
    mult.calcular()

    val div = Dividir()
    div.setNumero1(20)
    div.setNumero2(5)
    div.calcular()

    println("-----")

    // (3) Polimorfismo
    val perro = Perro()
    val gato = Gato()
    reproducirSonido(perro)
    reproducirSonido(gato)
}
