
appName = "Bye Polyglot"
version = "2.0"
number = 42
message = "Hello from Bye!"
pi = 3.14159
doubled = "number * 2;"
delay = "0;"
i = "0;"
counter = "0;"


    puts "=" * 60
    puts "RUBY"
    puts "=" * 60
    puts "Message: #{message}"
    puts "Nombre: #{number}"
    
    # Array et itération
    (1..5).each do |i|
        puts "  #{i} x #{number} = #{i * number}"
    end
    
    # Hash
    person = {name: "Ruby", age: 30, lang: "Ruby"}
    puts "Personne: #{person}"
