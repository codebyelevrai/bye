
<?php
$appName = "Bye Polyglot";
$version = "2.0";
$number = 42;
$message = "Hello from Bye!";
$pi = 3.14159;
$doubled = "number * 2;";
$delay = "0;";
$i = "0;";
$counter = "0;";


    echo str_repeat("=", 60) . "\n";
    echo "PHP\n";
    echo str_repeat("=", 60) . "\n";
    echo "Message: $message\n";
    echo "Nombre: $number\n";
    
    // Array
    $fruits = array("Pomme", "Banane", "Orange");
    echo "Fruits: " . implode(", ", $fruits) . "\n";
    
    // Fonction
    function multiply($a, $b) {
        return $a * $b;
    }
    
    echo "10 x 5 = " . multiply(10, 5) . "\n";
?>
