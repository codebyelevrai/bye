fn main() {
	let appName = "Bye Polyglot";
	let version = "2.0";
	let number = 42;
	let message = "Hello from Bye!";
	let pi = 3.14159;
	let doubled = "number * 2;";
	let delay = "0;";
	let i = "0;";
	let counter = "0;";


    println!("{}", "=".repeat(60));
    println!("RUST");
    println!("{}", "=".repeat(60));
    println!("Message: {}", message);
    println!("Nombre: {}", number);
    
    // Vector
    let mut numbers: Vec<i32> = vec![1, 2, 3, 4, 5];
    numbers.push(6);
    println!("Vecteur: {:?}", numbers);
    
    // Calcul
    let doubled = number * 2;
    println!("{} x 2 = {}", number, doubled);
    
    // Match
    match number {
        42 => println!("La réponse à tout!"),
        _ => println!("Un autre nombre"),
    }
}
