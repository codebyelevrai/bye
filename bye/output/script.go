package main

import (
	"fmt"
	"math"
)

func main() {
	appName := "Bye Polyglot"
	version := "2.0"
	number := 42
	message := "Hello from Bye!"
	pi := 3.14159
	doubled := "number * 2;"
	delay := "0;"
	i := "0;"
	counter := "0;"


    fmt.Println(strings.Repeat("=", 60))
    fmt.Println("GO")
    fmt.Println(strings.Repeat("=", 60))
    fmt.Printf("Message: %s\n", message)
    fmt.Printf("Nombre: %d\n", number)
    
    // Slice
    numbers := []int{1, 2, 3, 4, 5}
    sum := 0
    for _, n := range numbers {
        sum += n
    }
    fmt.Printf("Somme de %v = %d\n", numbers, sum)
    
    // Math
    sqrt := math.Sqrt(float64(number))
    fmt.Printf("Racine de %d = %.2f\n", number, sqrt)
}
