# chapter1_init.rpy

# ============================================================
#   ГЛАВА 1: ИНИЦИАЛИЗАЦИЯ
#   Переменные, персонажи, начальные настройки
# ============================================================

# ------------------------------------------------------------
#   ФЛАГИ ВЫПОЛНЕНИЯ ЗАДАНИЙ (13 ЗАДАНИЙ)
# ------------------------------------------------------------
default q_shells = False
default q_herbs = False
default q_greeting = False
default q_root = False
default q_crabs = False
default q_repair_roof = False
default q_skork_boat = False
default q_shrine_offering = False
default q_fish_for_family = False
default q_ancient_script = False
default q_totem_clean = False
default q_moon_flower = False
default q_glowing_moss = False
default q_ancient_script_done = False  # добавлен

# ------------------------------------------------------------
#   СЧЁТЧИК ВЫПОЛНЕННЫХ КВЕСТОВ
# ------------------------------------------------------------
default island_quests_done = 0
default all_quests_reward_claimed = False

# ------------------------------------------------------------
#   ФЛАГИ ДИАЛОГОВ С МАТЕРЬЮ
# ------------------------------------------------------------
default talked_to_mother = False
default talked_to_mother_herbs = False
default talked_to_mother_plants = False
default talked_to_mother_herbs_done = False
default talked_to_mother_shells_done = False
default talked_to_mother_youth = False
default talked_to_mother_hopes = False
default talked_to_mother_fears = False
default talked_to_mother_love = False
default talked_to_mother_advice = False
default talked_to_mother_amulet = False
default talked_to_mother_moon_flower_done = False
default mother_first_talk = False
default mother_hug_talk = False
default showed_fish_to_mother = False
default gave_nuts_to_mother = False

# ------------------------------------------------------------
#   ФЛАГИ ДИАЛОГОВ С ОТЦОМ
# ------------------------------------------------------------
default talked_to_father_help = False
default talked_to_father_tales = False
default talked_to_father_youth = False
default talked_to_father_giants = False
default talked_to_father_council = False
default father_first_talk = False
default father_sit_together_talk = False
default showed_fish_to_father = False

# ------------------------------------------------------------
#   ФЛАГИ ДИАЛОГОВ С КВЕ
# ------------------------------------------------------------
default talked_to_kve = False
default talked_to_kve_ancient = False
default talked_to_kve_prophecy = False
default talked_to_kve_roof = False
default q_repair_roof_done = False
default q_glowing_moss_asked = False
default talked_to_kve_moss_done = False
default kve_first_talk = False
default has_paper_coal = False
default found_ancient_coin = False
default talked_to_kve_coin = False
default talked_to_kve_youth = False
default talked_to_kve_alone = False

# ------------------------------------------------------------
#   ФЛАГИ ДИАЛОГОВ С КАБАНОМ
# ------------------------------------------------------------
default talked_to_boar = False
default talked_to_boar_done = False
default talked_to_boar_past = False
default boar_first_talk = False
default talked_to_boar_friends = False

# ------------------------------------------------------------
#   ФЛАГИ ДИАЛОГОВ С РЫБАКОМ
# ------------------------------------------------------------
default talked_to_fisher = False
default talked_to_fisher_done = False
default talked_to_fisher_advice = False
default talked_to_fisher_stories = False
default fisher_first_talk = False
default asked_funny_question = False
default talked_to_fisher_family = False
default talked_to_fisher_pirates = False
default talked_to_fisher_smoking = False

# ------------------------------------------------------------
#   ФЛАГИ ДИАЛОГОВ СО СКОРКОМ
# ------------------------------------------------------------
default talked_to_skork = False
default talked_to_skork_done = False
default talked_to_skork_travels = False
default talked_to_skork_reward = False
default skork_first_talk = False
default skork_quest_done = False
default talked_to_skork_maps = False
default talked_to_skork_alone = False

# ------------------------------------------------------------
# ------------------------------------------------------------
#   ФЛАГИ ВРЕМЕННЫХ СОБЫТИЙ
# ------------------------------------------------------------
default has_visited_cave = False
default has_visited_cliffs = False
default has_visited_mangroves = False
default has_visited_waterfall = False
default has_visited_ancient_tree = False
default has_visited_shipyard = False

# ------------------------------------------------------------
#   ТЕКУЩАЯ ЛОКАЦИЯ
# ------------------------------------------------------------
default current_location = "beach"

# ------------------------------------------------------------
#   ФЛАГ НАЧАЛА НАПАДЕНИЯ
# ------------------------------------------------------------
default attack_started = False

# ------------------------------------------------------------
#   ВЫБОР ПУТИ (ПЕЩЕРА ИЛИ ОТЕЦ)
# ------------------------------------------------------------
default choice_path = None

# ------------------------------------------------------------
#   ИНВЕНТАРЬ
# ------------------------------------------------------------
default inventory_items = []

# ------------------------------------------------------------
#   ОТНОШЕНИЯ С NPC
# ------------------------------------------------------------
default relation_father = 50
default relation_mother = 50
default relation_kve = 30
default relation_boar = 20
default relation_fisher = 20
default relation_skork = 20
