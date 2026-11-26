import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

from closet import Closet
from clothing import Top, Bottom, Jacket, LIGHT, HEAVY
from listener import OutfitListener
from outfitgenerator import OutfitGenerator
from viberule import Fancy, Comfy, Casual

closet = Closet()
generator = OutfitGenerator(closet)


root = tk.Tk()
root.title("Digital Closet")
root.geometry("500x650")
root.resizable(False, False)

# generation window (top left)
generate_frame = tk.Frame(root,borderwidth=1, relief="solid")
generate_frame.place(x=0,y=0, width=250, height=340)

tk.Label(generate_frame, text="Generate Outfit", font=("Arial", 13, "bold")).place(x=10, y=10)

tk.Label(generate_frame, text="Weather").place(x=10, y=40)
weather_menu = ttk.Combobox(generate_frame, values=["Sunny", "Rainy", "Snowy","Cloudy"], state="readonly")
weather_menu.place(x=85, y=40, width=150)
weather_menu.current(0)  

tk.Label(generate_frame, text="Temp.").place(x=10, y=70)
temp_entry = tk.Entry(generate_frame)
temp_entry.place(x=85, y=70, width=150)

tk.Label(generate_frame, text="Season").place(x=10, y=100)
season_menu = ttk.Combobox(generate_frame, values=["Spring", "Summer", "Fall", "Winter"], state="readonly")
season_menu.place(x=85, y=100, width=150)
season_menu.current(0)

vibe_rules = {
    "Casual": Casual(),
    "Fancy" : Fancy(),
    "Comfy" : Comfy(),

}

tk.Label(generate_frame, text = "Vibe").place(x=10,y=130)
vibe_menu = ttk.Combobox(generate_frame, values = list(vibe_rules) state = "readonly")
vibe_menu.place(x=85,y=130,width=150)
vibe_menu.current(0)

generate_button = tk.Button(generate_frame, text="Generate Outfit")
generate_button.place(x=10, y=165, width=225)

results_frame = tk.Frame(generate_frame, borderwidth=1, relief="solid")
results_frame.place(x=10, y=205, width=225, height=125)

top_result = tk.Label(results_frame, text="Top: ")
top_result.place(x=8, y=10)

bottom_result = tk.Label(results_frame, text="Bottom: ")
bottom_result.place(x=8, y=48)

jacket_result = tk.Label(results_frame, text="Jacket: ")
jacket_result.place(x=8, y=86)

# adding clothing items window (top right)
add_frame = tk.Frame(root,borderwidth=1, relief="solid")
add_frame.place(x=250,y=0, width=250, height=340)

tk.Label(add_frame, text="Add Clothing Item", font=("Arial", 13, "bold")).place(x=10, y=8)

tk.Label(add_frame, text="Type").place(x=10, y=35)
type_menu = ttk.Combobox(add_frame, values=["Top", "Bottom", "Jacket"], state="readonly")
type_menu.place(x=75, y=35, width=160)

tk.Label(add_frame, text= "Name").place(x=10, y=65)
name_entry = tk.Entry(add_frame)
name_entry.place(x=75, y=65, width=160)

tk.Label(add_frame, text="Color").place(x=10, y=95)
color_entry = tk.Entry(add_frame)
color_entry.place(x=75, y=95, width=160)

tk.Label(add_frame, text="Fabric").place(x=10, y=125)
#AI Generated Fabric Options
fabric_entry = ttk.Combobox(
    add_frame,
    values=sorted(LIGHT | HEAVY | {"denim", "leather", "polyester", "cotton"}),
    state="readonly",
)
fabric_entry.place(x=75, y=125, width=160)

fabric_guide_button = ttk.Button(add_frame, text="Guide")
fabric_guide_button.place(x=165, y=7, width=75)


tk.Label(add_frame, text="Seasons").place(x=10, y=152)

fall = tk.BooleanVar()
winter = tk.BooleanVar()
spring = tk.BooleanVar()
summer = tk.BooleanVar()

tk.Checkbutton(add_frame, text="Fall", variable=fall).place(x=10, y=174)
tk.Checkbutton(add_frame, text="Winter", variable=winter).place(x=115, y=174)
tk.Checkbutton(add_frame, text="Spring", variable=spring).place(x=10, y=198)
tk.Checkbutton(add_frame, text="Summer", variable=summer).place(x=115, y=198)

waterproof_frame = tk.Frame(add_frame)
waterproof_var = tk.StringVar(value="No")

tk.Label(waterproof_frame, text="Waterproof?").place(x=0, y=0)

tk.Radiobutton(
    waterproof_frame, text="Yes", variable=waterproof_var, value="Yes"
).place(x=0, y=21)

tk.Radiobutton(
    waterproof_frame, text="No", variable=waterproof_var, value="No"
).place(x=105, y=21)


add_button = tk.Button(add_frame, text="Add Item")
add_button.place(x=10, y=290, width=225)


# viewing closet window (bottom)
closet_frame = tk.Frame(root,borderwidth=1, relief="solid")
closet_frame.place(x=0,y=340, width=500, height=310)

tk.Label(closet_frame, text="Your Closet", font=("Arial", 13, "bold")).place(x=10, y=8)

closet_list = tk.Listbox(closet_frame)
closet_list.place(x=10, y=40, width=480, height=215)

item_count = tk.Label(closet_frame, text="Total Items: 0")
item_count.place(x=10, y=270, height=30)

delete_button = tk.Button(closet_frame, text="Delete Selected Item")
delete_button.place(x=330, y=270, width=170)

clear_button = tk.Button(closet_frame, text="Clear Closet")
clear_button.place(x=190, y=270, width=115)

def describe_item(item):
    return f"{item.get_color()} {item.get_fabric()} {item.get_name()}"

def refresh_closet_list():
    items = closet.get_items()
    closet_list.delete(0, tk.END)

    for item in items:
        closet_list.insert(
            tk.END, f"{item.get_color()} {item.get_fabric()} {item.get_name()}"
        )

    item_count.config(text=f"Total Items: {len(items)}")



def show_fabric_guide():
    messagebox.showinfo(
        "Fabric guide",
        "Temperature for tops and bottoms\n"
        "• linen, and chiffon work at 60°F or warmer.\n"
        "• Wool, fleece, and knit work at 70°F or cooler.\n"
        "• Denim, leather, polyester, and cotton have no fabric-based temperature limit.\n\n"
        "Seasons\n"
        "Check every season you would wear the item. The selected season "
        "must match one of those checks. \n\n"
        "Jackets\n"
        "Rain requires a waterproof jacket. In other weather, the app "
        "requires a jacket at 70°F or cooler. Jacket fabric does not "
        "affect the match.\n\n" 
        "Vibes\n"
        "• Casual:Any color in cotton, linen, or polyester  \n"
        "• Fancy: Muted colors in chiffon, silk, linen, or wool \n"
        "• Comfy: Muted colors in cotton, fleece, or knit \n\n"
        ,
        parent=root,
    )

def update_waterproof_visibility(event):
    if type_menu.get() == "Jacket":
        waterproof_frame.place(x=10, y=229, width=225, height=50)
    else:
        waterproof_frame.place_forget()

type_menu.bind("<<ComboboxSelected>>", update_waterproof_visibility)

def handle_add_item():
    item_type = type_menu.get()
    name = name_entry.get().strip()
    color = color_entry.get().strip()
    fabric = fabric_entry.get()

    seasons = []
    if fall.get():
        seasons.append("Fall")
    if winter.get():
        seasons.append("Winter")
    if spring.get():
        seasons.append("Spring")
    if summer.get():
        seasons.append("Summer")

    if not all((item_type, name, color, fabric, seasons)):
        messagebox.showerror("Error", "Please fill in all fields and select at least one season.")
        return
    

    if item_type == "Top":
        new_item = Top(name, color, fabric, seasons)
    elif item_type == "Bottom":
        new_item = Bottom(name, color, fabric, seasons)
    elif item_type == "Jacket":
        new_item = Jacket(name, color, fabric, seasons, waterproof_var.get() == "Yes")
    else:
        return
    
    

    closet.add_item(new_item)
    refresh_closet_list()

    name_entry.delete(0, tk.END)
    color_entry.delete(0, tk.END)
    fabric_entry.set("")
    type_menu.set("")

    fall.set(False)
    winter.set(False)
    spring.set(False)
    summer.set(False)

    waterproof_var.set("No")
    waterproof_frame.place_forget()

def handle_delete_selected_item():
    selected_rows = closet_list.curselection()

    if not selected_rows:
        messagebox.showinfo(
            message = "No item is selected!. \nSelect an item to delete.",
            parent=root
        )
        return 

    row = selected_rows[0]
    items = closet.get_items()
    selected_item = items[row]

    closet.remove_item(selected_item)
    refresh_closet_list()
    outfit_listener.clear_results()  




class GuiOutfitListener(OutfitListener):

    def clear_results(self):
        top_result.config(text="Top: ")
        bottom_result.config(text="Bottom: ")
        jacket_result.config(text="Jacket: ")

    def outfit_ready(self,outfit):
        top_result.config(text=f"Top: {describe_item(outfit['Top'])}")
        bottom_result.config(text=f"Bottom: {describe_item(outfit['Bottom'])}")

        jacket = outfit.get("Jacket")
        if jacket is None:
            jacket_result.config(text="Jacket: No need for one today")
        else:
            jacket_result.config(text=f"Jacket: {describe_item(jacket)}")


    def outfit_failed(self, message):
        self.clear_results()
        messagebox.showerror("Outfit isn't able to generate", message, parent = root)


def handle_generate_outfit():
    try:
        temperature = float(temp_entry.get().strip())

    except ValueError:
        outfit_listener.outfit_failed("Please enter a valid number in °F")
        return

    weather = weather_menu.get()
    season = season_menu.get()

    try:
        generator.generate(weather, temperature, season)
    except ValueError as e:
        outfit_listener.outfit_failed(str(e))


def handle_clear_closet():
    closet.clear()
    refresh_closet_list()  
    outfit_listener.clear_results()


outfit_listener = GuiOutfitListener()
generator.add_outfit_listener(outfit_listener)

delete_button.config(command=handle_delete_selected_item)
add_button.config(command=handle_add_item)
generate_button.config(command=handle_generate_outfit)
clear_button.config(command=handle_clear_closet)
fabric_guide_button.config(command=show_fabric_guide)


refresh_closet_list()
   
root.mainloop()