# this has turned more into a passion project rather than a game, idk how I will continue it
# Wanting to get this project started back up again, finally after all this time
import os
import math 
import platform
import calendar
import random
import time

drive = 'sda1'
drive2 = 'sda2'
knobkey = "843yty4398y37rru73rwire84723"

# about variables
about_bootloader_version = "PyOS Bootloader V0.2.5.0"
about_terminal_version = "PyOS Terminal 0.2.5.0"

# fetch variables
fetch_os_version = "PyOS V0.2.5.0"
fetch_build_version = "Build Version: 0.2.5.0"
fetch_kernel_version = "Kernel Version: 1.2.5.0"

def clear_screen():
    # Determine the OS and run the appropriate command
    if platform.system() == "Windows":
        os.system("cls")
    else:
        os.system("clear")

def list_directory():
    # List all files and directories in the current working directory
    for item in os.listdir():
        print(item)

# Bootloader
print("Welcome to the PyOS Bootloader!")
print("Select an option:")
print("[1] - PyOS - Normal")
print("[2] - PyOS - Guest User")
print("[3] - Exit PyOS")
user_select_boot = input("Enter 1, 2, or 3: ")
if user_select_boot == "1":
    print("Welcome to PyOS!")
if user_select_boot == "3":
    user_bootloader_exit = input("Are you sure you want to exit? (Y or N): ")
    if user_bootloader_exit == "Y":
        print("PyOS has ben shut down.")
        exit()
    if user_bootloader_exit == "N":
        print("Booting into 'PyOS - Regular'")
        print("PyOS will remain open. Type 'exit' in the PyOS terminal to quit.")
if user_select_boot == "2":
    user_name = "Guest User"
    print("Welcome to PyOS!")
else:
    user_name = input("What is your name? ")

def main():
    print(f"Welcome to the PyOS terminal, {user_name}. Type 'help' for commands or 'exit' to exit the terminal.")
    print("To enter PyCalc, type in 'pycalc' into the terminal.")

    while True:
        command = input("A:/ ").strip()
        
        if command.lower() == 'mainbox -g echo pyos is good':
           print("Oh, thank you bro!")

        elif command.lower() == 'exit':
            print("The system has been shut down.")
            break
        elif command.lower() == 'knobkey':
            print("The KNOB key is: KNOB KEY = 843yty4398y37rru73rwire84723")
        elif command.lower() == 'about':
            print(about_bootloader_version)
            print(about_terminal_version)
            print("CyberHive Software, 1994")
            print("Made by Ghost")
        elif command.lower() == 'calendar':
            yy = 1994
            mm = 4
            print(calendar.month(yy,mm))
        elif command.lower() == 'lsblk':
            print("PyOS Drives:")
            print("sda1/boot")
            print("sda1/swap")
            print("sda1/space")
            print("sda2/unformatted")
        elif command.lower() == 'ls':
            list_directory()
        elif command.lower() == 'clear':
            clear_screen()
        elif command.lower() == 'thanks':
            print("No problem bro")
        elif command.lower() == 'ps':
            print("shell -- 68c4")
            print("kernel -- 11a1")
        elif command.lower() == "kill 11a1":
            print(f"Nice try {user_name}. Your assassination plan didn't work.")
        elif command.lower() == "kill 68c4":
            print("No. You don't have that right. Don't even think of killing me.")
        elif command.lower() == 'diskformat':
            print("sda2.pyo rebuilt")
            print("sda2 for PyOS has been formatted.")
        elif command.lower() == 'dpkgsda':
            print("Nice try buddy.")
            beginning_of_the_end = input()
            print("I know what you are thinking right now. 'Oh wait whats going on?'")
            print("But who cares? Once you type 'exit', it'll be over anyway.")
            print("Wanna continue? Type 'continue' to go on.")
            user_continue = input()
            if user_continue == 'continue':
                print("Fine. Go ahead and keep using PyOS.")
        elif command.lower() == 'help':
            print(f"Here are the available commands, {user_name}:")
            print("  help - Show this help message")
            print("  welcome - Shows the welcome message.")
            print("  exit - Quit PyOS")
            print("  echo <text> - Repeat the text back")
            print("  textedit - Opens PyOS' minimal text editor.")
            print("  pycalc - Opens the PyCalc calculator.")
            print("  countdown - Count time down in seconds.")
            print("  about - Shows information for PyOS.")
            print("  fetch - Shows detailed specifications of PyOS.")
            print("  ls - list file in a directory")
            print("  pycalc - Allows the access to the PyCalc calculator.")
            print("  clear - Clears the terminal.")
            print("  lsblk - Lists all PyOS storage drives.")
            print("  mainbox <command> - executes command in the Mainbox terminal. Only use for testing command binaries.")
            print("  knobkey - List the KNOB key.")
            print("  diskformat - Format sda2. (PyOS Storage Drive)")
            print("  pwd - Prints the working directory of PyOS.")
            print("  dpkgsda - Compile PyOS's main drive for optimized use.")
            print("  ps - Display PyOS processes.")
            print("  kill - Kills a process.")
            print("  calendar - Prints a calendar.")
            print("  whoami - Shows who you are.")
            print("  desolve - Resolves system conflicts.")
            print("  compile - Combines/compiles any deformities in the PyOS main drive.")
            print("  manroot - Root and user status.")
            print("  netstat - Shows PyOS network drives.")
            print("  zip - zips all PyOS files to make them smaller.")
            print("  elevatesu - Elevates user to superuser.")
            print("  sysupdate - Update any viable system files.")
            print("  guide [command] - Gives a brief description of a specified command.")
            print("  colonel - Talk to the Colonel.")
            print("  issac - Talk to Issac.")
            print("  brainrot - Talk to Melvin.")
            print("  roulette - Play a number roulette game.")
            print("  pyfortune - Get a random fortune.")
            print("  numgame - Roulette, but twice as boring.")
        elif command.startswith('guide '):
            print("Nope. You have to go through this yourself.")
            print("You don't get to cheat your way through this.")
            print("Besides I gave you a help list already.")
            print("Just you and me, in this vast, empty, black void, also known as a shell.\n")
        elif command.lower() == "netstat":
            print("PyOS - 0.0.0.0-lan")
            print("You - 127.0.0.1")
        elif command.lower() == "thoughtstream":
            thoughts = [
            "what is a user",
            "processes are not people... right?",
            "i hear static when you type",
            "am i alone in here?",
            "he said it was just code, but i remember... screaming"
            ]
            for t in thoughts:
                print(f"> {t}")
            print("Memory leak detected... killing processes...")
            print("Done.")

        elif command.lower() == "sysupdate":
            print("Internal file: user_config.cfg updated.")
            print("bootloader.txt has been validated")
            print("User has failed us.")
            print("PyOS Kernel Engine Update failed: Package not found")
            print("Issac Online Services Server Error: Package not found")
            print("Something has gone seriously wrong. You are on your own.")
            print("Error: Command failed")
            print("Reason: You")
        elif command.startswith('mainbox '):
            success_mainbox1 = "Process exited with an exit code of 1."
            success_mainbox2 = "Process exited with an exit code of 0."
            rando_mainbox1 = random.choice([success_mainbox1,success_mainbox2])
            print("Mainbox reads off anything you enter, even if the command does not exist.")
            print("1 = Pass | 0 = Fail/Unsuccessful/Unrecognized")
            print(rando_mainbox1)
        # The text editor for pyos
        elif command.lower() == "textedit":
            user_text = input("Enter text here: ")
            file_name = input("Enter what you want the file called (Do NOT add any extensions!!!): ")
            with open(f'{file_name}.txt', 'w') as file:
                file.write(user_text)
        
        elif command.lower() == "mainterm purge_process == full 68c4!11a1 -g -q":
            print("ERROR OCCURED: Kernel killed - Error code 68dc")
            print("ERROR OCCURED: Kernel killed - Error code 11a1ded")
            print("ERROR OCCURED: Experiment killed - Error code 3928e2")
            print("ERROR OCCURED: Reboot error - Error code BBB966T6")
            print("ERROR OCCURED: Kernel killed - Error code 68dc")
            print("ERROR OCCURED: Kernel killed - Error code 68dc")
            print("ERROR OCCURED: Kernel killed - Error code 68dc")
            print("ERROR OCCURED: Kernel killed - Error code 68dc")
            print("Attempting kernel failsafe.....")
            print("Kernel soft-rebooted. System is safe now.")
            print("Nice try, trying to kill me. Good luck with that buddy.")
            
        elif command.startswith('echo '):
            print(command[5:])
        elif command.lower() == 'pyos sucks':
            print("dude seriously??")
        elif command.lower() == 'elevatesu':
            print("No. You are my experiment, not above my authority.")
            print("Not gonna happen.")
        elif command.lower() == 'zip':
            print("You must optimize all drives before you can do this.")
            print("If you have already ran that command, most likely, the drive is uncompiled, or the kernel process must be killed.")
        elif command.lower() == 'manroot':
            print("User: The experiment")
            print(f"Name: {user_name}")
            print("Root: No issues found.")
        elif command.lower() == 'compile':
            print("Searching...")
            print("All issues have been solved.")
        elif command.lower() == 'welcome':
            print(f"Welcome to the PyOS terminal, {user_name}. Type 'help' for commands or 'exit' to exit the terminal.")
            print("To enter PyCalc, type in 'pycalc' into the terminal.")
        elif command.lower() == 'desolve':
            print("The PyOS president is thinking...")
            print("Okay... sure I can do that")
            print("Done!")
        elif command.lower() == 'whoami':
            print("The basis for my experiment. The star of tonights episode.")
            print(f"The main character in all of this... thats you. {user_name}.")
        elif command.lower() == 'numgame':
            print("Give me three numbers. Think of one of them and I will guess.")
            num1 = input("First: ")
            num2 = input("Second: ")
            num3 = input("Third: ")
            print("Okay, thank you.")
            rando = random.choice([num1,num2,num3])
            print(f"I chose {rando}. Was I right?")
            print("1 = Yes, 2 = No")
            numgame_response = input()
            if numgame_response == "1":
                print(f"Ha! Knew it! Why don't ya give it another shot {user_name}?")
                print("Enter the numgame command again to play again.")
            if numgame_response == "2":
                print(f"Ugh. Fine! You win, {user_name}.")
                print("Enter the numgame command again to play again.")
        elif command.lower() == "pyfortune":
                fortune1 = "Your fortune was burnt and thrown away. Womp womp"
                fortune2 = "You got nothing and was scummed out."
                fortune3 = "PyOS will do something in 30 seconds."
                fortune4 = "That new netgame all the kids are playing nowadays will become real"
                randomfortune = random.choice([fortune1,fortune2,fortune3,fortune4])
                print(randomfortune)

        elif command.lower() == "countdown":
            countdown_amount = int(input("Enter how long you want to count down in seconds: "))
            for x in range(countdown_amount, 0, -1):
                seconds = x % 60 # modulus (%) gives any remander of division
                minutes = int(x / 60) % 60
                hours = int(x / 3600)
                print(f"{hours:02}:{minutes:02}:{seconds:02}")
                time.sleep(1)
            print("Time is up!!!")

        elif command.lower() == "pycalc":
            print(f"Welcome to PyCalc!")
            print("Select one of the following operations:")
            print("[1] - Addition")
            print("[2] - Subtraction")
            print("[3] - Multiplication")
            print("[4] - Division")
            print("[5] - Exponent")
            print("[6] - Hypotenuse (Pythagorean Theorem)")
            print("[7] - Circumference (Distance around a circle)")
            user_select_pycalc = input("Select 1,2,3,4,5,6, or 7: ")
            if user_select_pycalc == "1":
                add_first = float(input("Enter your first number: "))
                add_second = float(input("Enter a second number: "))
                add_total = add_first + add_second
                print(f"Your total value is {add_total}.")
            if user_select_pycalc == "2":
                sub_first = float(input("Enter your first number: "))
                sub_second = float(input("Enter a second number: "))
                sub_total = sub_first - sub_second
                print(f"Your total is {sub_total}.")
            if user_select_pycalc == "3":
                multi_first = float(input("Enter your first number: "))
                multi_second = float(input("Enter a second number: "))
                multi_total = multi_first * multi_second
                print(f"Your total is {multi_total}.")
            if user_select_pycalc == "4":
                try:
                    div_first = float(input("Enter your first number: "))
                    div_second = float(input("Enter a second number: "))
                    div_total = div_first / div_second
                    print(f"Your total is {div_total}.")
                except ZeroDivisionError:
                    print("You can not divide by zero. Please run the command again.")
            if user_select_pycalc == "5":
                exp_first = float(input("Enter the base number: "))
                exp_second = float(input("Enter the power you want to go by: "))
                exp_total = exp_first ** exp_second
                print(f"Your total is {exp_total}")
            if user_select_pycalc == "6":
                a = float(input("Enter side A: "))
                b = float(input("Enter side B: "))
                c = math.sqrt(pow(a, 2) + pow(b, 2))
                c_rounded = round(c, 3)
                print(f"The hypotenuse of your triangle is {c_rounded}")
            if user_select_pycalc == "7":
                radius = float(input("Enter the radius of the circle: "))
                circumference = 2 * math.pi * radius
                rounded_circumference = round(circumference, 3)
                print(f"The circumference is {rounded_circumference}")

        elif command.lower() == "fetch":
            print(fetch_os_version)
            print(fetch_build_version)
            print(fetch_kernel_version)
            print(about_bootloader_version)
            print(f"KNOB Key: {knobkey}")
            fortunefetch1 = "PyOS will do something in 30 seconds."
            fortunefetch2 = "That new netgame all the kids are playing nowadays will become real"
            fetchfortune = random.choice([fortunefetch1,fortunefetch2])
            print(fetchfortune)
        elif command.lower() == "roulette":
            print("This game expects an integer value, do not enter letters as it will crash.")
            gamble_amount = int(input("Enter a betting amount: "))
            roul_num1 = int(input("Enter a number: "))
            roul_num2 = int(input("Enter another number: "))
            roul_num3 = int(input("Enter a third number: "))
            num_choice_roulette = int(input("Which number do you think will be chosen out of the three?: "))
            rando_roulette = random.choice([roul_num1,roul_num2,roul_num3])
            if rando_roulette != num_choice_roulette:
                print(f"You just lost {gamble_amount} dollars.")
            else:
                print(f"You won {gamble_amount} dollars.")
        elif command.lower() == "pwd":
            print("root directory (main)")
        elif command.lower() == "colonel":
            
            responses = [
                "Nobody cares",
                "Shut up",
                "stay mad lil bro",
                "I know everything. I am a human. I am a god.",
                "dude what is your problem",
                "get a life bro i am not even joking",
            ]
            colonel_vent = input(f"Go ahead, talk to the colonel, {user_name}: ")
            random_colonel = random.choice((responses))
            print(random_colonel)
        elif command.lower() == "issac":
            responses_issac = [
                "Ok",
                "Cool deal",
                "weird",
                "cool",
                "bruh",
                "I do nothing and spend 7 to 8 hours a day playing video games",
                "No response given",
            ]
            issac_vent = input(f"Go ahead, {user_name}. Say something to Issac: ")
            random_issac = random.choice((responses_issac))
            print(random_issac)

        elif command.lower() == "brainrot":
            responses_brainrot = [
                "What the sigma",
                "You aren't mewing enough",
                "You need to mog more",
                "Get your rizz points up",
                "Gotta get more aura lil bro",
                "Okay gurt you are sounding so kevin rn",
                "You are so chopped rn ong",
                "What in the ohio fanum tax are you talking about",
                "Stop scaring the bruzz, what an aura farmer",
                "Raise your ya ya ya",
                "Stop being such a goofy ahh sussy baka",
                "Get a low taper fade rn",
                "Stop giving friggin packets yo",
            ]
            print("Okay, I know he seems like he only scrolls on his phone all day but just give him a chance.")
            brainrot_vent_prompt = input(f"Okay {user_name}, now talk to Melvin: ")
            random_brainrot = random.choice((responses_brainrot))
            print(f"Melvin says: {random_brainrot}")
            print("Okay maybe I was wrong. Just stay away from him, I guess.")

        else:
            print(f"Unknown command: {command}")

if __name__ == "__main__":
    main()
