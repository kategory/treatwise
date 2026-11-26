self.myButton = CTkButton(self, text="Mein Knopf")
self.myButton.pack()

self.exitButton

# Fügst du deinen Knopf vor self.exitButton ein, erscheint er über dem Exit-Knopf.
# Fügst du ihn nach self.exitButton ein, erscheint er unter dem Exit-Knopf.

CTkButton(self, text="Mein Knopf").pack() 



# Standardmäßig verwendet pack() die Einstellung side="top", wodurch alles untereinander gestapelt wird. Wenn du beiden Buttons side="left" gibst, reihen sie sich von links nach rechts aneinander:

self.button1 = ctk.CTkButton(self, text="Speichern")
self.button1.pack(side="left", padx=5)

# Die Alternative: grid() statt pack()



meinFont = ctk.CTkFont(family="Arial", size=16, weight="bold")

# 2. Button mit Farben und Font erstellen
self.myButton = ctk.CTkButton(
    self,
    text="Aufgabe speichern",
    fg_color="#2ECC71",          # Hintergrundfarbe (Hex-Code oder Farbname)
    hover_color="#27AE60",       # Hintergrundfarbe beim Drüberfahren mit der Maus
    text_color="#FFFFFF",        # Schriftfarbe
    font=meinFont               # Schriftart & Schriftgröße
)



def freieFunktion():
    print("Hallo Knopf aus der freien Funktion!")


command=freieFunktion


self.tasks = ()
self.applySortAndRender()
self.updateRewardSum()

