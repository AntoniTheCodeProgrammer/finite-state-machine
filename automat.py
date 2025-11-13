# AUTOMAT SKOŃCZONY
# Antoni Żmujdzin gr.1
import time
import os

class automat:
    def __init__(self):
        self.actual_place = "q0"
        self.accepted_places = ["q0"]
        self.all_places = ["q0"]
        self.possible_directions = ["0", "1"]
        self.core = {
            "q0" : {"0" : "q2", "1" : "q1"},
            "q1" : {"0" : "q3", "1" : "q0"},
            "q2" : {"0" : "q0", "1" : "q3"},
            "q3" : {"0" : "q1", "1" : "q2"}
        }

    def print_diagram(self, road):
        ACTUAL = "\033[46m"
        RED = "\033[41m"
        FOOT = "\033[21m"    
        RESET = "\033[0m"
        os.system('cls' if os.name == 'nt' else 'clear')
        print()
        print(f"     {RED}{FOOT}diagram{RESET}")

        time.sleep(3)

        i = 0
        for actual_q in self.all_places:
            colors = {
                "q0" : "q0",
                "q1" : "q1",
                "q2" : "q2",
                "q3" : "q3"
            }
            
            r0 = "-"
            r1 = "|"
            r2 = "|"
            r3 = "-"

            if i == len(road):
                ACTUAL = "\033[42m"
                colors[self.all_places[0]] = f"{ACTUAL}"+actual_q+f"{RESET}"
                ACTUAL = "\033[43m"
            else:
                match actual_q + road[i]:
                    case "q00":
                        r1 = f"{ACTUAL}"+road[i]+f"{RESET}" 
                    case "q01":
                        r0 = f"{ACTUAL}"+road[i]+f"{RESET}" 
                    case "q10":
                        r2 = f"{ACTUAL}"+road[i]+f"{RESET}" 
                    case "q11":
                        r0 = f"{ACTUAL}"+road[i]+f"{RESET}" 
                    case "q20":
                        r1 = f"{ACTUAL}"+road[i]+f"{RESET}" 
                    case "q21":
                        r3 = f"{ACTUAL}"+road[i]+f"{RESET}" 
                    case "q30":
                        r2 = f"{ACTUAL}"+road[i]+f"{RESET}" 
                    case "q31":
                        r3 = f"{ACTUAL}"+road[i]+f"{RESET}" 

            colors[actual_q] = f"{ACTUAL}"+actual_q+f"{RESET}"

            
            print("\033[3H")

            print(f"("+colors["q0"]+") ------- ("+colors["q1"]+")")
            print("  |           |  ")
            print("  |           |  ")
            print("  |           |  ")
            print("  |           |  ")
            print("  |           |  ")
            print(f"("+colors["q2"]+") ------- ("+colors["q3"]+")")

            time.sleep(1)
            print("\033[3H")
            

            print(f"("+colors["q0"]+") ---"+r0+"--- ("+colors["q1"]+")")
            print("  |           |  ")
            print("  |           |  ")
            print("  "+r1+"           "+r2+"  ")
            print("  |           |  ")
            print("  |           |  ")
            print(f"("+colors["q2"]+") ---"+r3+"--- ("+colors["q3"]+")")

            time.sleep(1)
            i += 1

        return 0

    def simulate(self, road):
        for direction in road:
            if direction not in self.possible_directions:
                return "Droga może zawierać tylko zera(0) i jedynki(1)"
            new_place = self.core[self.actual_place][direction]
            # print(self.actual_place + " with " + direction + " -> " + new_place)
            self.actual_place = new_place
            self.all_places.append(self.actual_place)

        self.print_diagram(road)

        print()
        print(self.all_places[0] + " -> " + self.all_places[-1])
        print()
        if self.actual_place in self.accepted_places:
            return "Ciąg zaakceptowany"
        else:
            return "Ciąg nie zaakceptowany"
        
    
a1 = automat()
road = input("Podaj ciag skladajacy sie z zer(0) i jedynke(1): ")

print(a1.simulate(road))