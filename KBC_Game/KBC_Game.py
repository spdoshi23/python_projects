import random
import os

ques = [

    # LEVEL 1 — ₹1,000
    [
        ["Which planet is known as the Red Planet?",
         "Earth", "Mars", "Jupiter", "Venus"],

        ["How many days are there in a leap year?",
         "365", "364", "366", "367"],

        ["Which is the national animal of India?",
         "Lion", "Bengal Tiger", "Elephant", "Leopard"],

        ["Which gas do humans primarily need for respiration?",
         "Nitrogen", "Carbon dioxide", "Hydrogen", "Oxygen"],

        ["What is the capital of Japan?",
         "Beijing", "Tokyo", "Seoul", "Bangkok"]
    ],

    # LEVEL 2 — ₹2,000
    [
        ["Which is the largest ocean on Earth?",
         "Atlantic Ocean", "Indian Ocean", "Pacific Ocean", "Arctic Ocean"],

        ["Who wrote India's national anthem?",
         "Rabindranath Tagore", "Bankim Chandra Chatterjee",
         "Sarojini Naidu", "Subramania Bharati"],

        ["What is the chemical symbol for gold?",
         "Ag", "Fe", "Go", "Au"],

        ["Which organ pumps blood throughout the human body?",
         "Lungs", "Heart", "Kidney", "Liver"],

        ["Which is the smallest prime number?",
         "0", "1", "2", "3"]
    ],

    # LEVEL 3 — ₹3,000
    [
        ["Which Indian state is famous for the backwaters of Alleppey?",
         "Karnataka", "Kerala", "Goa", "Tamil Nadu"],

        ["Who invented the telephone?",
         "Thomas Edison", "Nikola Tesla",
         "Alexander Graham Bell", "James Watt"],

        ["Which is the hardest naturally occurring substance?",
         "Iron", "Quartz", "Graphite", "Diamond"],

        ["How many players are there in a cricket team on the field?",
         "9", "10", "11", "12"],

        ["Which country is home to the Great Pyramids of Giza?",
         "Greece", "Egypt", "Mexico", "Iraq"]
    ],

    # LEVEL 4 — ₹5,000
    [
        ["What is the SI unit of electric current?",
         "Volt", "Ohm", "Watt", "Ampere"],

        ["Who was the first President of India?",
         "Dr. Rajendra Prasad", "Dr. S. Radhakrishnan",
         "Jawaharlal Nehru", "Zakir Hussain"],

        ["Which vitamin is produced in the skin through sunlight exposure?",
         "Vitamin A", "Vitamin B12", "Vitamin D", "Vitamin C"],

        ["Which is the longest river in India by total length within the country?",
         "Yamuna", "Ganga", "Godavari", "Narmada"],

        ["What does CPU stand for?",
         "Central Processing Unit", "Computer Power Utility",
         "Central Program Utility", "Control Processing User"]
    ],

    # LEVEL 5 — ₹10,000
    [
        ["Which Mughal emperor commissioned the Taj Mahal?",
         "Akbar", "Babur", "Aurangzeb", "Shah Jahan"],

        ["What is the approximate speed of light in vacuum?",
         "30,000 km/s", "150,000 km/s",
         "300,000 km/s", "500,000 km/s"],

        ["Which Indian scientist is popularly known as the Missile Man of India?",
         "Homi J. Bhabha", "A. P. J. Abdul Kalam",
         "C. V. Raman", "Vikram Sarabhai"],

        ["Which blood group is commonly called the universal red-cell donor type?",
         "AB+", "A+", "B-", "O-"],

        ["Which is the largest gland in the human body?",
         "Pancreas", "Thyroid", "Liver", "Pituitary"]
    ],

    # LEVEL 6 — ₹20,000
    [
        ["Which treaty formally ended World War I between Germany and the Allied Powers?",
         "Treaty of Paris", "Treaty of Versailles",
         "Treaty of Rome", "Treaty of Vienna"],

        ["What is the approximate value of pi?",
         "2.718", "1.618", "3.142", "4.669"],

        ["Which Indian state has the longest coastline?",
         "Maharashtra", "Andhra Pradesh", "Tamil Nadu", "Gujarat"],

        ["Which programming language was developed by James Gosling at Sun Microsystems?",
         "Python", "Java", "C#", "Ruby"],

        ["What is the study of earthquakes called?",
         "Meteorology", "Ecology", "Seismology", "Astronomy"]
    ],

    # LEVEL 7 — ₹40,000
    [
        ["Who proposed the three laws of planetary motion?",
         "Galileo Galilei", "Isaac Newton",
         "Nicolaus Copernicus", "Johannes Kepler"],

        ["Which is the deepest known ocean trench?",
         "Java Trench", "Mariana Trench",
         "Tonga Trench", "Puerto Rico Trench"],

        ["In which year was India's first satellite, Aryabhata, launched?",
         "1969", "1972", "1975", "1980"],

        ["Which data structure follows the LIFO principle?",
         "Queue", "Stack", "Linked List", "Tree"],

        ["Which element has the atomic number 26?",
         "Copper", "Zinc", "Iron", "Nickel"]
    ],

    # LEVEL 8 — ₹80,000
    [
        ["Which economist wrote The Wealth of Nations?",
         "John Maynard Keynes", "Adam Smith",
         "Karl Marx", "David Ricardo"],

        ["What is the functional unit of the kidney?",
         "Neuron", "Alveolus", "Nephron", "Axon"],

        ["Which Indian mathematician is famous for contributions to number theory and infinite series?",
         "Aryabhata", "Brahmagupta",
         "Bhaskara II", "Srinivasa Ramanujan"],

        ["Which protocol is primarily used to securely transfer web pages?",
         "FTP", "HTTP", "HTTPS", "SMTP"],

        ["Which layer of Earth's atmosphere contains most of the ozone layer?",
         "Troposphere", "Stratosphere",
         "Mesosphere", "Thermosphere"]
    ],

    # LEVEL 9 — ₹1,60,000
    [
        ["Which physicist formulated the uncertainty principle?",
         "Max Planck", "Niels Bohr",
         "Werner Heisenberg", "Erwin Schrodinger"],

        ["Which country was formerly known as Abyssinia?",
         "Sudan", "Ethiopia", "Somalia", "Eritrea"],

        ["Which Indian space mission successfully achieved a soft landing near the Moon's south polar region in 2023?",
         "Chandrayaan-1", "Chandrayaan-2",
         "Mangalyaan", "Chandrayaan-3"],

        ["What is the time complexity of binary search in a sorted array?",
         "O(n)", "O(log n)", "O(n²)", "O(1)"],

        ["Which enzyme is primarily responsible for breaking down starch in human saliva?",
         "Pepsin", "Lipase", "Amylase", "Trypsin"]
    ],

    # LEVEL 10 — ₹3,20,000
    [
        ["Who was the first woman to win a Nobel Prize?",
         "Mother Teresa", "Marie Curie",
         "Rosalind Franklin", "Dorothy Hodgkin"],

        ["Which Indian classical dance form originated in Andhra Pradesh?",
         "Kathak", "Odissi", "Bharatanatyam", "Kuchipudi"],

        ["What is the boundary surrounding a black hole beyond which nothing can escape called?",
         "Singularity", "Event Horizon",
         "Accretion Disk", "Photon Sphere"],

        ["Which sorting algorithm has an average-case time complexity of O(n log n)?",
         "Bubble Sort", "Selection Sort", "Merge Sort", "Linear Search"],

        ["Which vitamin contains cobalt as a central component?",
         "Vitamin B1", "Vitamin B6", "Vitamin B12", "Vitamin K"]
    ],

    # LEVEL 11 — ₹6,40,000
    [
        ["Which mathematician introduced the concept of a Turing machine?",
         "John von Neumann", "Alan Turing",
         "Kurt Godel", "Claude Shannon"],

        ["Which strait separates Asia and North America?",
         "Strait of Malacca", "Strait of Gibraltar",
         "Bering Strait", "Bosporus Strait"],

        ["What is the SI unit of magnetic flux?",
         "Tesla", "Weber", "Henry", "Gauss"],

        ["Which Indian constitutional article deals with the abolition of untouchability?",
         "Article 14", "Article 17", "Article 19", "Article 21"],

        ["Which of these is a stable sorting algorithm?",
         "Heap Sort", "Quick Sort", "Merge Sort", "Selection Sort"]
    ],

    # LEVEL 12 — ₹12,50,000
    [
        ["Which scientist discovered the neutron in 1932?",
         "Ernest Rutherford", "James Chadwick",
         "J. J. Thomson", "Enrico Fermi"],

        ["Which ancient Indian university was located in present-day Bihar?",
         "Takshashila", "Vallabhi", "Nalanda", "Vikramashila"],

        ["What is the process by which plants lose water vapour through their leaves called?",
         "Photosynthesis", "Transpiration",
         "Respiration", "Germination"],

        ["Which logic gate produces an output of 1 only when both inputs are 1?",
         "OR", "XOR", "NAND", "AND"],

        ["Which planet has the shortest day in our solar system?",
         "Mercury", "Earth", "Jupiter", "Neptune"]
    ],

    # LEVEL 13 — ₹25,00,000
    [
        ["Who developed the first successful polio vaccine?",
         "Alexander Fleming", "Jonas Salk",
         "Louis Pasteur", "Edward Jenner"],

        ["Which Indian mathematician is associated with the number 1729, known as the Hardy-Ramanujan number?",
         "Aryabhata", "Bhaskara I",
         "Srinivasa Ramanujan", "D. R. Kaprekar"],

        ["What is the boundary between Earth's crust and mantle called?",
         "Gutenberg discontinuity", "Lehmann discontinuity",
         "Mohorovicic discontinuity", "Conrad discontinuity"],

        ["In database management, what does ACID stand for?",
         "Atomicity, Consistency, Isolation, Durability",
         "Accuracy, Control, Integrity, Data",
         "Atomicity, Control, Isolation, Dependency",
         "Access, Consistency, Integrity, Durability"],

        ["Which country gifted the Statue of Liberty to the United States?",
         "United Kingdom", "Germany", "France", "Italy"]
    ],

    # LEVEL 14 — ₹50,00,000
    [
        ["Which physicist proposed the exclusion principle?",
         "Wolfgang Pauli", "Paul Dirac",
         "Enrico Fermi", "Richard Feynman"],

        ["Which Gupta emperor was known by the title Vikramaditya?",
         "Chandragupta Maurya", "Samudragupta",
         "Chandragupta II", "Skandagupta"],

        ["What is the study of fungi called?",
         "Phycology", "Mycology", "Bryology", "Lichenology"],

        ["Which algorithm finds the shortest path in a graph with non-negative edge weights?",
         "Kruskal's Algorithm", "Prim's Algorithm",
         "Dijkstra's Algorithm", "Floyd's Cycle Algorithm"],

        ["Which moon of Saturn has a dense atmosphere and liquid hydrocarbon lakes?",
         "Europa", "Ganymede", "Titan", "Enceladus"]
    ],

    # LEVEL 15 — ₹1 CRORE
    [
        ["Which theorem states that every non-constant polynomial with complex coefficients has at least one complex root?",
         "Fermat's Last Theorem", "Fundamental Theorem of Algebra",
         "Godel's Incompleteness Theorem", "Rolle's Theorem"],

        ["Which revolutionary was a prominent leader of the Hindustan Socialist Republican Association?",
         "Bal Gangadhar Tilak", "Lala Lajpat Rai",
         "Chandrashekhar Azad", "Dadabhai Naoroji"],

        ["Which particle mediates the strong nuclear force?",
         "Photon", "Gluon", "Graviton", "W boson"],

        ["What is the worst-case time complexity of Quick Sort?",
         "O(n log n)", "O(log n)", "O(n²)", "O(n)"],

        ["Which mathematician is credited with the incompleteness theorems?",
         "Georg Cantor", "David Hilbert",
         "Bertrand Russell", "Kurt Godel"]
    ],

    # LEVEL 16 — ₹7 CRORE
    [
        ["Which conjecture was famously proved by Andrew Wiles?",
         "Goldbach Conjecture", "Twin Prime Conjecture",
         "Fermat's Last Theorem", "Riemann Hypothesis"],

        ["Which ancient Indian astronomer wrote the Aryabhatiya?",
         "Varahamihira", "Brahmagupta",
         "Bhaskara II", "Aryabhata"],

        ["Which mathematical object describes spacetime curvature in Einstein's general relativity?",
         "Riemann curvature tensor", "Laplace operator",
         "Fourier transform", "Dirac delta function"],

        ["Which computer scientist co-introduced public-key cryptography with Whitfield Diffie?",
         "Ron Rivest", "Martin Hellman",
         "Ralph Merkle", "Adi Shamir"],

        ["Which is the heaviest naturally occurring element found in significant quantities on Earth?",
         "Uranium", "Plutonium", "Thorium", "Radium"]
    ]
]


ans = [
    # Level 1
    ["B", "C", "B", "D", "B"],

    # Level 2
    ["C", "A", "D", "B", "C"],

    # Level 3
    ["B", "C", "D", "C", "B"],

    # Level 4
    ["D", "A", "C", "B", "A"],

    # Level 5
    ["D", "C", "B", "D", "C"],

    # Level 6
    ["B", "C", "D", "B", "C"],

    # Level 7
    ["D", "B", "C", "B", "C"],

    # Level 8
    ["B", "C", "D", "C", "B"],

    # Level 9
    ["C", "B", "D", "B", "C"],

    # Level 10
    ["B", "D", "B", "C", "C"],

    # Level 11
    ["B", "C", "B", "B", "C"],

    # Level 12
    ["B", "C", "B", "D", "C"],

    # Level 13
    ["B", "C", "C", "A", "C"],

    # Level 14
    ["A", "C", "B", "C", "C"],

    # Level 15
    ["B", "C", "B", "C", "D"],

    # Level 16
    ["C", "D", "A", "B", "A"]
]


hints = [

    # LEVEL 1 — ₹1,000
    [
        "It is often associated with its reddish appearance.",
        "It occurs once every four years in the usual calendar cycle.",
        "It is a large striped feline.",
        "It is essential for human breathing.",
        "It is also known as the capital of the Land of the Rising Sun."
    ],

    # LEVEL 2 — ₹2,000
    [
        "It covers more area than any other ocean.",
        "He also composed the song Jana Gana Mana.",
        "Its chemical symbol comes from the Latin word Aurum.",
        "It beats continuously to circulate blood.",
        "It is the only even prime number."
    ],

    # LEVEL 3 — ₹3,000
    [
        "It is a southern Indian state famous for its waterways.",
        "He is credited with patenting the telephone in the 19th century.",
        "It is commonly used in jewellery and cutting tools.",
        "A cricket team consists of eleven players.",
        "It is a North African country famous for ancient monuments."
    ],

    # LEVEL 4 — ₹5,000
    [
        "Its unit symbol is A.",
        "He became India's first President after independence.",
        "It is commonly called the sunshine vitamin.",
        "It flows through northern India and is considered sacred.",
        "It is the main processing component of a computer."
    ],

    # LEVEL 5 — ₹10,000
    [
        "He built the famous monument in memory of Mumtaz Mahal.",
        "Its approximate value is 3 × 10^5 kilometres per second.",
        "He later became the President of India and led India's missile programme.",
        "This blood group is often used as the emergency red-cell donor type.",
        "It is located in the upper right portion of the abdomen."
    ],

    # LEVEL 6 — ₹20,000
    [
        "It was signed in 1919 following the First World War.",
        "It is the ratio of a circle's circumference to its diameter.",
        "It lies on India's western coast.",
        "Its name is also the name of a popular programming language.",
        "It is a branch of geophysics concerned with seismic waves."
    ],

    # LEVEL 7 — ₹40,000
    [
        "He was a German astronomer who studied planetary orbits.",
        "It lies in the Pacific Ocean near the Mariana Islands.",
        "The satellite was launched in the mid-1970s.",
        "It follows the Last In, First Out principle.",
        "Its symbol is Fe."
    ],

    # LEVEL 8 — ₹80,000
    [
        "He was an influential Scottish economist.",
        "It is the microscopic filtering unit of the kidney.",
        "He made major discoveries in number theory and mathematical series.",
        "It uses encryption to secure communication over the web.",
        "It lies above the troposphere and below the mesosphere."
    ],

    # LEVEL 9 — ₹1,60,000
    [
        "His principle is a fundamental concept in quantum mechanics.",
        "It is located in the Horn of Africa.",
        "It was India's third lunar exploration mission.",
        "It repeatedly divides the search interval into two halves.",
        "It is also found in human pancreatic secretions."
    ],

    # LEVEL 10 — ₹3,20,000
    [
        "She won Nobel Prizes in both Physics and Chemistry.",
        "It is a classical dance form associated with Andhra Pradesh.",
        "It is the outer boundary of a black hole.",
        "It divides and merges smaller sorted sections.",
        "It is also known as cobalamin."
    ],

    # LEVEL 11 — ₹6,40,000
    [
        "His famous theoretical machine became a foundation of computer science.",
        "It is named after a region between Russia and Alaska.",
        "Its SI unit is named after a German physicist.",
        "It is part of the Fundamental Rights in the Indian Constitution.",
        "It preserves the relative order of equal elements."
    ],

    # LEVEL 12 — ₹12,50,000
    [
        "He was a British physicist who worked at the Cavendish Laboratory.",
        "It was one of the world's most renowned ancient centres of learning.",
        "It begins with the letter T and occurs mainly through stomata.",
        "It requires both inputs to be high for a high output.",
        "It is the largest planet in our solar system."
    ],

    # LEVEL 13 — ₹25,00,000
    [
        "His vaccine was first tested on a large scale in the 1950s.",
        "His collaboration with G. H. Hardy is associated with this famous number.",
        "It is also called the Moho discontinuity.",
        "These four properties are fundamental to reliable database transactions.",
        "It is a European country known for the Eiffel Tower."
    ],

    # LEVEL 14 — ₹50,00,000
    [
        "His principle explains why identical fermions cannot occupy the same quantum state.",
        "He was a Gupta ruler who used the title Vikramaditya.",
        "The word comes from the Greek words meaning fungus and study.",
        "It is named after a Dutch computer scientist.",
        "It is Saturn's largest natural satellite."
    ],

    # LEVEL 15 — ₹1 CRORE
    [
        "It is a foundational result in complex number theory.",
        "He was a revolutionary who operated during India's independence movement.",
        "It carries the strong interaction between quarks.",
        "Its worst case occurs when partitions become highly unbalanced.",
        "He was an Austrian-American mathematician known for his famous theorems."
    ],

    # LEVEL 16 — ₹7 CRORE
    [
        "It concerns integer solutions to equations involving powers greater than two.",
        "He was an ancient Indian mathematician and astronomer.",
        "It is a tensor used in Einstein's theory of gravity.",
        "His surname is also part of the name of a cryptographic key-exchange protocol.",
        "Its chemical symbol is U."
    ]
]


prize = [1000, 2000, 3000, 5000, 10000, 20000, 40000, 80000, 160000, 320000, 640000, 1250000, 2500000, 5000000, 10000000, 70000000]


confirmed_prize = 0
quit_game = False
used_5050 = False
used_phone = False
used_flip = False
for i in range(0, len(ques)):
    os.system('cls' if os.name == 'nt' else 'clear')
    str1 = "KAUN BANEGA CROREPATI"
    str2 = "LIFELINES"
    current_ques_index = random.randrange(len(ques[i]))
    current_ques = ques[i][current_ques_index]
    current_ans = ans[i][current_ques_index]
    current_hint = hints[i][current_ques_index]  
    valid_options = ["A", "B", "C", "D"]         

    print("===================================================")
    print(str1.center(50))
    print("===================================================\n")

    print(f"Prize Money: {prize[i]}\n")

    print(f"{i+1}. {current_ques[0]}")
    print(f"A. {current_ques[1]}")
    print(f"B. {current_ques[2]}")
    print(f"C. {current_ques[3]}")
    print(f"D. {current_ques[4]}")

    while True:
        user_input = input("\nEnter \n 'A': to give answer \n 'B': to take lifeline \n 'C': to quit\n> ").upper()

        if user_input == "A":
            while True:
                user_ans = input("Enter your answer: ").upper()
                print("")
                if user_ans in valid_options:
                    break
                else:
                    print("Invalid input! Enter from:", valid_options)

            if user_ans == current_ans:
                print(prize[i], "rupees won!!!\n")
                if i >= 0 and i <= 3:
                    confirmed_prize = 0
                elif i >= 4 and i <= 8:
                    confirmed_prize = 10000
                elif i >= 9 and i <= 15:
                    confirmed_prize = 320000
                    if i == len(ques) - 1:
                        print("Congratulations! You won", prize[i], "rupees")
                if i != len(ques) - 1:
                    input("Press Enter for next question...")
                break  
            else:
                print("wrong answer")
                print("you win", confirmed_prize, "rupees")
                quit_game = True  
                break

        elif user_input == "B":
            if used_5050 and used_phone and used_flip:
                print("No lifelines left!\n")
                continue
            print("---------------------------------------------------")
            print(str2.center(50))
            if not used_5050:
                print("1. 50-50")
            if not used_phone:
                print("2. Phone a Friend")
            if not used_flip:
                print("3. Flip Question")

            life_choice = input("Choose lifeline (1, 2, or 3): ")
            print("")
            # 1. 50-50
            if life_choice == "1" and not used_5050:
                used_5050 = True
                wrong_options = ["A", "B", "C", "D"]
                wrong_options.remove(current_ans)
                keep_wrong = random.choice(wrong_options)
                valid_options = [current_ans, keep_wrong]
                valid_options.sort()

                print("Remaining options:")
                if "A" in valid_options:
                    print(f"A. {current_ques[1]}")
                if "B" in valid_options:
                    print(f"B. {current_ques[2]}")
                if "C" in valid_options:
                    print(f"C. {current_ques[3]}")
                if "D" in valid_options:
                    print(f"D. {current_ques[4]}")

            # 2. Phone a Friend
            elif life_choice == "2" and not used_phone:
                used_phone = True
                print("Hint:", current_hint)

            # 3. Flip Question
            elif life_choice == "3" and not used_flip:
                used_flip = True
                new_index = current_ques_index
                while new_index == current_ques_index:
                    new_index = random.randrange(len(ques[i]))
                current_ques_index = new_index
                current_ques = ques[i][current_ques_index]
                current_ans = ans[i][current_ques_index]
                current_hint = hints[i][current_ques_index]
                valid_options = ["A", "B", "C", "D"]

                print("\nNew Question:")
                print(f"{i+1}. {current_ques[0]}")
                print(f"A. {current_ques[1]}")
                print(f"B. {current_ques[2]}")
                print(f"C. {current_ques[3]}")
                print(f"D. {current_ques[4]}")

            else:
                print("Lifeline not available or invalid choice!")

        elif user_input == "C":
            if i == 0:
                print("You quit! You win 0 rupees")
            else:
                print("You quit! You win", prize[i - 1], "rupees")
            quit_game = True
            break

        else:
            print("Invalid choice!")

    if quit_game:
        break