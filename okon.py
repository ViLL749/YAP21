import tkinter as tk
from tkinter import messagebox
import random

# --- Справочник рецептов ---
recipes = {
    'Борщ': 'Отварите мясо, добавьте свеклу, капусту, картофель и морковь. Варите до готовности.',
    'Окрошка': 'Порежьте овощи и колбасу, залейте квасом или кефиром, добавьте сметану.',
    'Солянка': 'Обжарьте лук, огурцы, добавьте мясо и томатную пасту. Варите с бульоном.',
    'Щи': 'Отварите капусту с картофелем и морковью. Добавьте лук и специи.',
    'Куриный суп': 'Сварите курицу, добавьте лапшу и морковь. Варите до готовности.',
    'Пельмени': 'Слепите пельмени из теста и фарша, варите в подсоленной воде 7–10 минут.',
    'Плов': 'Обжарьте мясо с морковью и луком, добавьте рис и воду, готовьте под крышкой.',
    'Жаркое': 'Обжарьте мясо и картошку, добавьте специи и немного воды. Тушите до мягкости.',
    'Картошка с грибами': 'Обжарьте грибы с луком, добавьте картофель и жарьте до готовности.',
    'Паста карбонара': 'Отварите спагетти, добавьте бекон, яйцо и сыр пармезан.',
    'Блины': 'Смешайте молоко, яйца, муку и сахар. Выпекайте блины на сковороде.',
    'Оладьи': 'Смешайте кефир, яйцо, муку и сахар. Обжаривайте на сковороде.',
    'Сырники': 'Смешайте творог, яйцо, сахар и муку. Обжарьте до золотистой корочки.',
    'Шарлотка': 'Смешайте яйца, сахар, муку и яблоки. Выпекайте 40 минут.',
    'Панкейки': 'Смешайте молоко, муку, яйца и разрыхлитель. Жарьте на сковороде.',
    'Овсяное печенье': 'Смешайте овсянку, мёд, масло и муку. Выпекайте до золотистого цвета.',
    'Тирамису': 'Выложите слой савоярди с кофе и кремом из маскарпоне. Охладите.',
    'Наполеон': 'Испеките коржи, промажьте кремом. Дайте настояться 6–8 часов.',
    'Чизкейк': 'Сделайте основу из печенья, добавьте творожную массу и запеките.',
    'Медовик': 'Слои медовых коржей промажьте сметанным кремом и дайте настояться.',
    'Пудинг': 'Смешайте молоко, яйца, сахар и ваниль. Выпекайте до загустения.',
    'Цезарь': 'Смешайте салат, курицу, сухарики и соус Цезарь.',
    'Оливье': 'Порежьте картофель, яйца, колбасу, огурцы и горошек. Заправьте майонезом.',
    'Селедка под шубой': 'Слоями выложите свеклу, картофель, морковь, яйца и сельдь с майонезом.',
    'Греческий салат': 'Смешайте помидоры, огурцы, сыр фета, маслины и лук.',
    'Рататуй': 'Нарежьте овощи, выложите слоями, запеките в духовке с оливковым маслом.',
    'Курица терияки': 'Обжарьте курицу и залейте соусом терияки. Подайте с рисом.',
    'Лазанья': 'Выложите слоями соус, мясо и тесто. Посыпьте сыром и запеките.',
    'Суп-пюре из тыквы': 'Отварите тыкву, пробейте блендером, добавьте сливки и специи.'
}

HELP_TEXT = (
    "Список команд:\n\n"
    "• Показать все рецепты — список всех блюд.\n"
    "• Найти рецепт — поиск по названию.\n"
    "• Случайный рецепт — выбрать случайное блюдо.\n"
    "• Выход — закрыть программу."
)

# --- Функции ---
def show_all():
    listbox.delete(0, tk.END)
    for name in sorted(recipes.keys()):
        listbox.insert(tk.END, name)

def show_recipe(event=None):
    selection = listbox.curselection()
    if not selection:
        return
    name = listbox.get(selection)
    text.delete(1.0, tk.END)
    text.insert(tk.END, f"{name}\n\n{recipes[name]}")

def find_recipe():
    query = entry.get().strip().capitalize()
    if not query:
        messagebox.showinfo("Поиск", "Введите название рецепта.")
        return
    if query in recipes:
        text.delete(1.0, tk.END)
        text.insert(tk.END, f"{query}\n\n{recipes[query]}")
    else:
        messagebox.showinfo("Результат", f"Рецепт '{query}' не найден.")

def random_recipe():
    name = random.choice(list(recipes.keys()))
    text.delete(1.0, tk.END)
    text.insert(tk.END, f"🎲 {name}\n\n{recipes[name]}")

def show_help():
    messagebox.showinfo("Справка", HELP_TEXT)

# --- Окно ---
root = tk.Tk()
root.title("Справочник кулинара")
root.geometry("600x400")
root.resizable(False, False)

# --- Элементы интерфейса ---
frame_left = tk.Frame(root)
frame_left.pack(side=tk.LEFT, padx=10, pady=10, fill=tk.Y)

frame_right = tk.Frame(root)
frame_right.pack(side=tk.RIGHT, padx=10, pady=10, fill=tk.BOTH, expand=True)

entry = tk.Entry(frame_left, width=25)
entry.pack(pady=5)

tk.Button(frame_left, text="Найти рецепт", command=find_recipe, width=20).pack(pady=5)
tk.Button(frame_left, text="Показать все", command=show_all, width=20).pack(pady=5)
tk.Button(frame_left, text="Случайный рецепт", command=random_recipe, width=20).pack(pady=5)
tk.Button(frame_left, text="Справка", command=show_help, width=20).pack(pady=5)
tk.Button(frame_left, text="Выход", command=root.destroy, width=20).pack(pady=5)

listbox = tk.Listbox(frame_left, width=25, height=15)
listbox.pack(pady=5)
listbox.bind("<<ListboxSelect>>", show_recipe)

text = tk.Text(frame_right, wrap=tk.WORD, font=("Arial", 12))
text.pack(fill=tk.BOTH, expand=True)

# --- Запуск ---
show_all()
root.mainloop()
