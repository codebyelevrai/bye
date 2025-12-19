
appName = "Bye Polyglot"
version = "2.0"
number = 42
message = "Hello from Bye!"
pi = 3.14159
doubled = "number * 2;"
delay = "0;"
i = "0;"
counter = "0;"


    print(string.rep("=", 60))
    print("LUA")
    print(string.rep("=", 60))
    print("Message: " .. message)
    print("Nombre: " .. number)
    
    -- Table
    local heroes = {"Mario", "Luigi", "Peach"}
    for i, hero in ipairs(heroes) do
        print("  Héros " .. i .. ": " .. hero)
    end
    
    -- Fonction
    function factorial(n)
        if n <= 1 then
            return 1
        else
            return n * factorial(n - 1)
        end
    end
    
    print("Factorielle de 5: " .. factorial(5))
