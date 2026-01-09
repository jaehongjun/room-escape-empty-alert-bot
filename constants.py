# Branch Mappings (zizumNum)
BRANCHES = {
    "GANGNAM": "3",            # 강남점 (Gangnam)
    "GANGNAM_THE_OREUM": "14", # 강남 더오름
    "WOOJU_LIKE": "16",        # 우주라이크
    "MEMORY_COMPANY": "18",    # 메모리 컴퍼니
    "LOG_IN_1": "19",          # 로그인1 (Log In 1)
    "LOG_IN_2": "20",          # 로그인2 (Log In 2)
    "STATION": "22",           # 스테이션 (구 OTHER_BRANCH)
    "WHO_IS_THERE": "23",      # 후즈데어 (Who's There)
}

# Theme Mappings (themeNum)
# Flattened list for ID lookup
THEMES = {
    # Gangnam (3)
    "WOLYA_AEDAM": "5",       # 월야애담
    "SALRANG_LAB": "6",       # 살랑살랑연구소
    "GEU_KKA_JI": "7",        # 그카지말라캤자나

    # Gangnam The Oreum (14)
    "NED": "48",
    "ANGELIO": "51",

    # Wooju Like (16)
    "US": "55",           # US
    "WANNA_GO_HOME": "56", # WANNA GO HOME

    # Memory Company (18)
    "FILM_BY_EDDY": "57",
    "FILM_BY_STEVE": "58",
    "FILM_BY_BOB": "59",

    # Log In 1 (19)
    "MONEY_MONEY_PKG": "60",  # 머니머니패키지 (주의: 스테이션 머니머니와 다름)
    "FOR_FREE": "63",         # FREE (FOR FREE)

    # Log In 2 (20)
    "BACK_TO_THE_SCENE_PLUS": "61", # BACK TO THE SCENE+
    "A_GENTLE_MONDAY": "64",        # A GENTLE MONDAY

    # Station (22)
    "MONEY_MONEY": "65",      # 머니머니 패키지/부동산
    "MY_ROOM": "66",          # 내 방
    "NOSTALGIA_VISTA": "67",  # Nostalgia Vista (기존 EMOTION/TEST)

    # Who's There (23)
    "TUTU_ADVENTURE": "69",   # 투투 어드벤쳐
    "GWEROK": "70",           # 괴록
    "AYAKO": "71",            # 아야코
}

# Hierarchical Mapping for UI/Validation
# Branch ID -> List of Theme Keys
THEMES_BY_BRANCH = {
    "3": ["WOLYA_AEDAM", "SALRANG_LAB", "GEU_KKA_JI"],
    "14": ["NED", "ANGELIO"],
    "16": ["US", "WANNA_GO_HOME"],
    "18": ["FILM_BY_EDDY", "FILM_BY_STEVE", "FILM_BY_BOB"],
    "19": ["MONEY_MONEY_PKG", "FOR_FREE"],
    "20": ["BACK_TO_THE_SCENE_PLUS", "A_GENTLE_MONDAY"],
    "22": ["MONEY_MONEY", "NOSTALGIA_VISTA", "MY_ROOM"],
    "23": ["TUTU_ADVENTURE", "GWEROK", "AYAKO"]
}

# Korean Display Names for UI
BRANCH_KO = {
    "3": "강남점",
    "14": "강남 더오름",
    "16": "우주라이크",
    "18": "메모리 컴퍼니",
    "19": "로그인1",
    "20": "로그인2",
    "22": "스테이션",
    "23": "후즈데어"
}

THEME_KO = {
    "48": "네드",
    "51": "엔젤리오",
    "5": "월야애담",
    "6": "살랑살랑연구소",
    "7": "그카지말라캤자나",
    "55": "US",
    "56": "WANNA GO HOME",
    "57": "FILM BY EDDY",
    "58": "FILM BY STEVE",
    "59": "FILM BY BOB",
    "60": "머니머니패키지",
    "63": "FOR FREE",
    "61": "BACK TO THE SCENE+",
    "64": "A GENTLE MONDAY",
    "65": "머니머니 부동산",
    "66": "내 방",
    "67": "Nostalgia Vista",
    "69": "투투 어드벤쳐",
    "70": "괴록",
    "71": "AYAKO"
}

def get_zizum_id(value):
    """Returns the ID if value is a known name, else returns value as is."""
    return BRANCHES.get(value.upper(), value)

def get_theme_id(value):
    """Returns the ID if value is a known name, else returns value as is."""
    return THEMES.get(value.upper(), value)

def get_branch_name(id):
    """Reverse lookup for logging"""
    # Prefer Korean name if available
    if str(id) in BRANCH_KO:
        return BRANCH_KO[str(id)]
        
    for name, bid in BRANCHES.items():
        if str(bid) == str(id):
            return name
    return id

def get_theme_name(id):
    """Reverse lookup for logging"""
    # Prefer Korean name if available
    if str(id) in THEME_KO:
        return THEME_KO[str(id)]

    for name, tid in THEMES.items():
        if str(tid) == str(id):
            return name
    return id
