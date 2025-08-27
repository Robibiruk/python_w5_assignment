class Avengers:
    def __init__(self, name, power, nickname):
        self.name = name
        self.power = power
        self.nickname = nickname

    def __str__(self):
        return "Name: %s, Power: %s, Nickname: %s" % (self.name, self.power, self.nickname)
    

class Team_Leader(Avengers):
    def __init__(self, leader, name, power, nickname):
        self.leader = leader
        super().__init__(name, power, nickname)

    def __str__(self):
        return f"{self.leader}, {super().__str__()}"


# Objects
A1 = Avengers("Iron Man", "Genius-level intellect", "Millionaire playboy")
A2 = Team_Leader("Team Leader Info", "Captain America", "Super Soldier Serum", "Capsicle")
A3 = Avengers("Thor", "God of Thunder", "Point Break")
A4 = Avengers("Hulk", "Superhuman Strength", "The Big Guy")

# Print results
print(A2)
print(A1)
print(A3)
print(A4)
