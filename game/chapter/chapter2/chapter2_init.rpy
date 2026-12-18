# chapter2_init.rpy
# Глава 2: линейная драматическая история на корабле.

# Состояние Миэль.
default hope = 0
default miel_health = 3
default day_number_ch2 = 1

# Скорк и связь с первой главой.
default met_skork = False
default talked_to_skork_daughter = False
default talked_to_skork_sea_maps = False
default talked_to_skork_escape = False
default talked_to_skork_storm = False

# Шептунья.
default met_shep = False
default shep_trust = False
default shep_alive = True
default shep_saved = False
default talked_to_shep_past = False
default talked_to_shep_magic = False
default talked_to_shep_future = False
default talked_to_shep_miel = False

# События побега.
default plan_revealed = False
default storm_started = False
default keys_caught = False
default helped_shep = False
default skork_goodbye = False
default master_reaction = None
default found_bird_cache = False
default helped_crocodile = False
default crocodile_ally = False
default used_bird_cache = False
default heard_storm_talk = False
default met_otter = False
default fought_prisoners = False

# Сны и важные моменты.
default dream_one_done = False
default dream_two_done = False
default dream_three_done = False
default dream_four_done = False
default dream_five_done = False
default ate_rotten = False
default shared_food_with_skork = False

# Служебные флаги прохождения главы.
default chapter2_run_initialized = False
default chapter2_failure_reason = ""
default chapter2_arrived_on_shore = False
default ship_exploded = False
