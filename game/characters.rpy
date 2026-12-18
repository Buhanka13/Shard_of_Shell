# characters.rpy

# ============================================================
#   ПЕРСОНАЖИ — ИМЕНА, ЦВЕТА И СПРАЙТЫ
#   Каждый персонаж сгруппирован: сначала имя и цвет,
#   затем изображения эмоций.
# ============================================================

# ------------------------------------------------------------
#   МИЭЛЬ (главная героиня)
# ------------------------------------------------------------
define miel_char = Character("Миэль", color="#ffcc66")

image miel happy = "characters/miel/miel_happy.png"
image miel sad = "characters/miel/miel_sad.png"
image miel angry = "characters/miel/miel_angry.png"
image miel scared = "characters/miel/miel_scared.png"
image miel thoughtful = "characters/miel/miel_thoughtful.png"


# ------------------------------------------------------------
#   ОТЕЦ (Са'Марр)
# ------------------------------------------------------------
define father = Character("Са'Марр", color="#d4a017")

image father smile = "characters/father/father_happy.png"
image father serious = "characters/father/father_serious.png"
image father concerned = "characters/father/father_sad.png"


# ------------------------------------------------------------
#   МАТЬ (Тира)
# ------------------------------------------------------------
define mother = Character("Тира", color="#87ceeb")

image mother smile = "characters/mother/mother_happy.png"
image mother serious = "characters/mother/mother_angry.png"
image mother worried = "characters/mother/mother_sad.png"


# ------------------------------------------------------------
#   КВЕ (старуха-птица)
# ------------------------------------------------------------
define kve = Character("Кве", color="#8fbc8f")

image kve smile = "characters/kve/kve_happy.png"
image kve serious = "characters/kve/kve_serious.png"


# ------------------------------------------------------------
#   УГРЮМЫЙ КАБАН
# ------------------------------------------------------------
define boar = Character("Угрюмый кабан", color="#8b4513")

image boar = "characters/boar/boar_happy.png"


# ------------------------------------------------------------
#   РЫБАК (волк)
# ------------------------------------------------------------
define fisher = Character("Рыбак", color="#4682b4")

image fisher = "characters/fisher/fisher_happy.png"


# ------------------------------------------------------------
#   СКОРК (ящер)
# ------------------------------------------------------------
define skork = Character("Скорк", color="#556b2f")

image skork = "characters/skork/skork_happy.png"


# ------------------------------------------------------------
#   ШЕПТУНЬЯ (тифлинг)
# ------------------------------------------------------------
define shep = Character("Шептунья", color="#b22222")

image shep = "characters/shep/shep.png"


# ------------------------------------------------------------
#   МОЛОДОЙ КРОКОДИЛ (пленник)
# ------------------------------------------------------------
define kroc = Character("Молодой крокодил", color="#2e8b57")

image kroc = "characters/kroc/kroc.png"


# ------------------------------------------------------------
#   Старая выдра (пленник)
# ------------------------------------------------------------
define otter = Character("Старая выдра", color="#8fbc8f")

image otter = "characters/otter/otter.png"


# ------------------------------------------------------------
#   ПИРАТЫ
# ------------------------------------------------------------
define hook = Character("Крюкастый", color="#708090")
image hook = "characters/hook/hook_happy.png"

define wooden_leg = Character("Деревянная Нога", color="#8b7355")
image wooden_leg = "characters/wooden_leg/wooden_leg_happy.png"

define master_char = Character("Хозяин", color="#ffd700")
image master_char = "characters/master/master_happy.png"


# ------------------------------------------------------------
#   НАРРАТОР (без имени)
# ------------------------------------------------------------
define narrator = Character(None)