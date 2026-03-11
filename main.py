import random, json, os

#nerdle
#random class I'm using to clear the terminal between attemps
#using sys.clear() (a static method, as opposed to an instance method)
class sys:
    @staticmethod
    def cls():
        if True:
            command = 'clear'
            if os.name in ('nt', 'dos'):  # If Machine is running on Windows, use cls
                command = 'cls'
            os.system(command)
        pass

#big class that controls the game
class mwrdl:
    #init function that is called when an instance of the class is created
    #the self here is just an object that python uses to represent the specific
    #instance and differentiate it from others for method/functions.
    def __init__(self, tries):
        self.tries = tries
        self.gameover = False
        self.attemps = []
        self.nameArt = '''███╗   ██╗███████╗██████╗ ██████╗ ██╗     ███████╗
████╗  ██║██╔════╝██╔══██╗██╔══██╗██║     ██╔════╝
██╔██╗ ██║█████╗  ██████╔╝██║  ██║██║     █████╗
██║╚██╗██║██╔══╝  ██╔══██╗██║  ██║██║     ██╔══╝
██║ ╚████║███████╗██║  ██║██████╔╝███████╗███████╗
╚═╝  ╚═══╝╚══════╝╚═╝  ╚═╝╚═════╝ ╚══════╝╚══════╝'''
        self.play()

    def play(self):
        self.rand = mwrdl.choose_rand()
        #test code to rig it with a known answer
        #self.rand = [5, [1, 3, 4, 8]]
        #print(self.rand)
        self.set_vars()
        sys.cls()
        print("Welcome to:")
        print(self.nameArt)
        print("The goal of this game is to find 4 numbers that when put into the equation: a + b * c - d")
        print("Equal the result, which for this game is: " + str(self.answer))
        print("Your input should be 4 different numbers (1-9) formatted as either: 1 2 3 4  or  1 + 2 * 3 - 4")
        print("Remember PEMDAS, and best of luck!")
        #run a loop intil you win or loose
        self.guess_loop()

    def guess_loop(self):
        #runs a loop until the "break" function is called
        while True:
            validInput = False
            while not validInput:
                self.userIn = input("What is your guess?\n")
                feedback = mwrdl.parse_input(self.userIn)
                if type(feedback) == type([]):
                    ggg = []
                    for x in self.attemps:
                        ggg.append(x[0])
                    if feedback in ggg:
                        print("Invalid Input: Answer already tried!")
                    else:
                        validInput = True
                elif feedback != False:
                    print("Invalid Input:\n" + str(feedback))
                else:
                    defaultError = "Input should be 4 different numnbers (1-9) formatted as: 1 2 3 4  or  1 + 2 * 3 - 4"
                    print("Invalid Input:\n " + defaultError)
            self.handle_valid(feedback)
            if self.gameover != False:
                break
        print("Game over: you " + self.gameover)

    def handle_valid(self, cor):
        res = self.is_correct(cor)
        if res == True:
            self.handle_correct(cor)
        else:
            print(f"{cor[0]} + {cor[1]} * {cor[2]} - {cor[3]} = {res} not {self.answer}")


    def is_correct(self, cor):
        res = cor[0] + cor[1] * cor[2] - cor[3]
        if res == self.answer:
            return True
        else:
            return res

    def handle_correct(self, cor):
        lint = []
        for x in range(len(cor)):
            if cor[x] == self.rand[1][x]:
                lint.append('$')
                self.avalible[cor[x]] = '$'
            elif cor[x] in self.rand[1]:
                lint.append('?')
                self.avalible[cor[x]] = '?'
            else:
                lint.append(' ')
                self.avalible[cor[x]] = "X"
        self.attemps.append([cor, lint])
        self.pretty_print()
        self.gameover = "won! (woo!)"
        for x in lint:
            if not x == "$":
                self.gameover = False
        if len(self.attemps) >= 6:
            self.gameover = "lost. The answer was " + str(self.rand)


    def pretty_print(self):
        sys.cls()
        print(self.nameArt)
        for x in range(self.tries):
            print("+-----+-----+-----+-----+-----+")
            try:
                a = self.attemps[x]
            except IndexError:
                a = [[" ", " ", " ", " "], [" ", " ", " ", " "]]
            except Exception as e:
                print(e)
            if len(str(self.answer)) == 3:
                num = f" {self.answer} "
            elif len(str(self.answer)) == 2:
                num = f" {self.answer}  "
            elif len(str(self.answer)) == 1:
                num = f"  {self.answer}  "
            else:
                print("ERRORORORORR answer too short/long")
            print(f"| {a[1][0]}{a[0][0]}{a[1][0]} + {a[1][1]}{a[0][1]}{a[1][1]} * {a[1][2]}{a[0][2]}{a[1][2]} - {a[1][3]}{a[0][3]}{a[1][3]} ={num}|", )
        print("+-----+-----+-----+-----+-----+")
        print("Key: $ - Right number right place, ? - Right number wrong place, X - Number tried and not used")
        print("Numbers:")
        av = ""
        for x in range(1, len(self.avalible)):
            si = self.avalible[x]
            av += f"{si}{x}{si}, "
        si = self.avalible[len(self.avalible)]
        av += f"{si}{len(self.avalible)}{si}"
        print(av)

    def set_vars(self):
        self.a = self.rand[1][0]
        self.b = self.rand[1][1]
        self.c = self.rand[1][2]
        self.d = self.rand[1][3]
        self.answer = self.rand[0]
        self.avalible = {}
        for x in range(1, 10):
            self.avalible[x] = ''

    @staticmethod
    def choose_rand():
        json = mwrdl.read_from_json()
        #json = mwrdl.gen_json()
        #print(len(json))
        return json[random.randrange(len(json))]

    @staticmethod
    def parse_input(inp):
        nums = ['1', '2', '3', '4', '5', '6', '7', '8', '9']
        clean = inp.replace(' ', '')
        if len(clean) == 4:
            for x in clean:
                if x in nums:
                    if clean.count(x) != 1:
                        return "The number " + str(x) + " is used multiple times.\nA number should only be used once!"
                elif x == "0":
                    return "This game only uses numbers 1-9."
                else:
                    return str(x) + " is not a number!"
            return [int(clean[0]), int(clean[1]), int(clean[2]), int(clean[3])]
        elif len(clean) == 7:
            special = {1 : "+", 3 : "*", 5 : "-"}
            for x in range(len(clean)):
                if x in special.keys():
                    if clean[x] != special[x]:
                        return False
                else:
                    if clean[x] in nums:
                        if clean.count(clean[x]) != 1:
                            return "The number " + str(clean[x]) + " is used multiple times.\nA number should only be used once!"
                    elif clean[x] == "0":
                        return "This game only uses numbers 1-9."
                    else:
                        return str(clean[x]) + " is not a number!"
            return [int(clean[0]), int(clean[2]), int(clean[4]), int(clean[6])]
        else:
            return False

    #-- MAKE TABLE --
    @staticmethod
    def gen_json():
        alpha = []
        for a in range(1, 10):
            for b in range(1, 10):
                for c in range(1, 10):
                    for d in range(1, 10):
                        if a == b or a == c or a == d or b == c or b == d or c == d:
                            pass
                        else:
                            result = a + b * c - d
                            alpha.append([result, [a, b, c, d]])
        mwrdl.write_to_json(alpha)
        #return alpha

    @staticmethod
    def read_from_json():
        with open('table.json', 'r') as openfile:
            return json.load(openfile)

    @staticmethod
    def write_to_json(dict):
        with open("table.json", "w") as outfile:
            json.dump(dict, outfile)


#uncomment this line to generate the table
#mwrdl.gen_json()

#this line creates an instace of the wordle game object defined
#On line 17 which starts the game with its __init__() funtion.
game = mwrdl(6)

#a + b * c - d
