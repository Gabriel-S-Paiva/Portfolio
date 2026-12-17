for grupo, ficheiros in grupos_pipelines.items():
    try:
        print(f"\nAvaliação do {grupo}...")
        
        # --- REGRESSÃO ---
        with open(ficheiros['reg'], 'rb') as f_reg:
            pipeline_reg = pickle.load(f_reg)
        pred_reg = pipeline_reg.predict(X_reg)
        score_reg = r2_score(y_real_reg, pred_reg)
        
        # --- CLASSIFICAÇÃO ---
        with open(ficheiros['class'], 'rb') as f_class:
            pipeline_class = pickle.load(f_class)
        pred_class = pipeline_class.predict(X_class)
        score_class = f1_score(y_real_class, pred_class, average='macro') 
        
        # Métrica combinada para o Leaderboard
        # Média aritmética simples para o ranking geral
        score_final = (score_reg + score_class) / 2
        
        print(f"-> Regressão (R2): {score_reg:.4f} | Classificação (F1): {score_class:.4f}")
        print(f"-> Score Combinado Final: {score_final:.4f}")
