# grammar.py

CNF_GRAMMAR = {
    # --- 1. TERMINAL PRODUCTIONS (A -> 'a') ---
    'DET': ['the', 'a', 'an'],
    'N_S': ['cat', 'dog', 'man', 'professor', 'developer', 'he', 'she', 'it', 'mom', 'food', 'boy'],
    'N_P': ['cats', 'dogs', 'men', 'students', 'programmers', 'you', 'we', 'they', 'i'],
    
    'BE_S': ['is'],     
    'BE_P': ['are'],    
    'BE_1': ['am'],     
    
    'V_S': ['eats', 'sees', 'chases', 'likes', 'writes', 'codes', 'debugs', 'goes', 'brings'], 
    'V_P': ['eat', 'see', 'chase', 'like', 'write', 'code', 'debug', 'go', 'bring', 'know'],   
    
    'ADJ': ['smart', 'lazy', 'delicious', 'late', 'here'],
    'NOUN_P': ['teacher', 'doctor', 'chef', 'professor', 'developer', 'group'],

    'OBJ': ['fish', 'code', 'bugs', 'python', 'coffee', 'syntax', 'letter', 'school', 'umbrella', 'book'],
    'DO_S': ['does'], 'DO_P': ['do'],
    'NEG': ['not'], 'Q_MARK': ['?'],

    # --- 2. NON-TERMINAL PRODUCTIONS (A -> BC) ---
    'S': [
        ['NP_S', 'VP_V_S'], ['NP_P', 'VP_V_P'], 
        ['NP_S', 'VP_N_S'], ['NP_P', 'VP_N_P'], ['NP_1', 'VP_N_1'], 
        ['NP_S', 'NEG_V_S'], ['NP_P', 'NEG_V_P'], 
        ['NP_S', 'NEG_N_S'], ['NP_P', 'NEG_N_P'], ['NP_1', 'NEG_N_1'], 
        ['DO_S', 'BODY_V_S'], ['DO_P', 'BODY_V_P'], 
        ['BE_S', 'BODY_N_S'], ['BE_P', 'BODY_N_P'], ['BE_1', 'BODY_N_1']
    ],

    # --- NOUN PHRASE (NP) ---
    'NP_S': [['DET', 'N_S']], 'NP_P': [['DET', 'N_P']], 'NP_1': [['i']],
    'ADJ_NOUN': [['ADJ', 'NOUN_P']], 
    'DET_ADJ': [['DET', 'ADJ_NOUN']], 
    'DET_NOUN_P': [['DET', 'NOUN_P']], 

    # --- VERB PHRASE (VP) VERBA ---
    'VP_V_S': [['V_S', 'NP_OBJ']], 'VP_V_P': [['V_P', 'NP_OBJ']],
    'NP_OBJ': [['DET', 'OBJ']],

    # --- VERB PHRASE (VP) NOMINA ---
    'VP_N_S': [['BE_S', 'ADJ'], ['BE_S', 'DET_NOUN_P'], ['BE_S', 'DET_ADJ'], ['BE_S', 'NOUN_P']],
    'VP_N_P': [['BE_P', 'ADJ'], ['BE_P', 'DET_NOUN_P'], ['BE_P', 'DET_ADJ'], ['BE_P', 'NOUN_P']],
    'VP_N_1': [['BE_1', 'ADJ'], ['BE_1', 'DET_NOUN_P'], ['BE_1', 'DET_ADJ'], ['BE_1', 'NOUN_P']],

    # --- NEGATIVE HELPERS ---
    'NEG_V_S': [['DO_S', 'NOT_V']], 'NEG_V_P': [['DO_P', 'NOT_V']], 
    'NOT_V': [['NEG', 'V_P']],

    'NEG_N_S': [['BE_S', 'NOT_C']], 'NEG_N_P': [['BE_P', 'NOT_C']], 'NEG_N_1': [['BE_1', 'NOT_C']], 
    'NOT_C': [
        ['NEG', 'ADJ'], ['NEG', 'DET_NOUN_P'], 
        ['NEG', 'DET_ADJ'], ['NEG', 'NOUN_P']
    ],

    # --- INTERROGATIVE HELPERS ---
    'BODY_V_S': [['NP_S', 'TAIL_V']], 'BODY_V_P': [['NP_P', 'TAIL_V']], 
    'TAIL_V': [['V_P', 'Q_MARK']],

    'BODY_N_1': [['NP_1', 'TAIL_N']], 'BODY_N_S': [['NP_S', 'TAIL_N']], 'BODY_N_P': [['NP_P', 'TAIL_N']], 
    'TAIL_N': [
        ['ADJ', 'Q_MARK'], ['DET_NOUN_P', 'Q_MARK'], 
        ['NOUN_P', 'Q_MARK'], ['DET_ADJ', 'Q_MARK']
    ]
}

# --- 3. BARE NOUNS SUPPORT ---
CNF_GRAMMAR['NP_S'].extend(CNF_GRAMMAR['N_S'])
CNF_GRAMMAR['NP_P'].extend(CNF_GRAMMAR['N_P'])
CNF_GRAMMAR['NP_OBJ'].extend(CNF_GRAMMAR['OBJ'])
CNF_GRAMMAR['VP_V_S'].extend(CNF_GRAMMAR['V_S'])
CNF_GRAMMAR['VP_V_P'].extend(CNF_GRAMMAR['V_P'])