import pygad
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
def crop_prediction_model(input_N,input_P,input_K):
    df=pd.read_csv('Crop_recommendation.csv')
    from sklearn.linear_model import LinearRegression
    #input_N=int(input("Enter N value:"))
    #input_P=int(input("Enter P value:"))
    #input_K=int(input("Enter K value:"))
    def get_initial_population(df,N,P,K,n_samples=20,random_state=42):
      return df[[(df['N'] == N) & (df['P'] == P) & (df['K'] ==K)]].sample(n=20, random_state=42).to_numpy()
    input_array = [input_N, input_P, input_K]
    y_pred = []
    y_true = []
#   crops for prediction 
    for crop in ['rice','maize','chickpea','kidneybeans','coffee']:
      #print(crop+":")
      input = df[['N','P','K']].loc[df['label']==crop].sample(3).values.tolist()
  #input = input[0]
      for input_array in input:
        y_true += [crop]
        weights = np.array([1,1,1])/5 # initial testing with equal weightage of all parameters
        def calculate_fitness(row,weights):
            candidate_array = np.array(row[:3]) # Convert row to NumPy array
            input_array = np.array([input_N, input_P, input_K])
            deviations = np.abs(input_array.astype(np.float64) - candidate_array.astype(np.float64))  # Calculate deviations
            fitness = -np.sum(weights * deviations)  # Calculate fitness
            return fitness

        df['Fitness'] = df.apply(lambda row: calculate_fitness(row.values, weights), axis=1)
        temp = [df['Fitness'].loc[df['label'] == crop].min() for crop in ['rice', 'maize', 'chickpea', 'kidneybeans', 'coffee']]
        min_index = temp.index(np.max(temp))
        min_crop = ['rice','maize','chickpea','kidneybeans','coffee'][min_index]
        #print(temp)
        #print(min_crop)


        X = df[['N','P','K','temperature','humidity','ph','rainfall']].loc[df['label']==min_crop]
        y = df['Fitness'].loc[df['label']==min_crop]


        lrmodel = LinearRegression()
        lrmodel.fit(X,y)
        weights = lrmodel.coef_

        def fitness_func_weights(ga_instance,solution, solution_idx):

          N = solution[0]
          P = solution[1]
          K = solution[2]
          temperature = solution[3]
          humidity = solution[4]
          ph = solution[5]
          rainfall = solution[6]

          predicted_yield =  (weights[0] * N) + (weights[1] * P) + (weights[2] * K) + (weights[3] * temperature) + (weights[4] * humidity) + (weights[5] * ph)


          # Maximize crop yield, so higher yield = better fitness.
          fitness = predicted_yield

          return fitness

        initial_pop = df[['N','P','K','temperature','humidity','ph','rainfall']].loc[df['label']==min_crop].sample(n=20,random_state=42).to_numpy()

        ga_instance = pygad.GA(num_generations=20,
                            num_parents_mating=4,
                            fitness_func=fitness_func_weights,
                            sol_per_pop=8,
                            num_genes=13,
                            #gene_space=[{"low":param_min[i],"high":param_max[i]} for i in range(len(param_min))],
                            init_range_low=-2,
                            init_range_high=5,
                            parent_selection_type="rws",
                            keep_parents=1,
                            crossover_type="uniform",
                            mutation_type="random",
                            mutation_percent_genes=10,
                            initial_population = initial_pop,
                            save_solutions=True)
        ga_instance.run()
        solution_weights, solution_fitness_weights, solution_idx_weights = ga_instance.best_solution()
        best_N, best_P, best_K, best_temperature, best_humidity, best_ph, best_rainfall = solution_weights

        best_crop = None
        best_score = -np.inf
        crop_names = ['rice','maize','chickpea','kidneybeans','coffee']

        fitness_values = []

        def checking(row):
            return (best_N-row['N'])**2 + (best_P-row['P'])**2 + (best_K-row['K'])**2 + (best_temperature-row['temperature'])**2 + (best_humidity-row['humidity'])**2 + (best_ph-row['ph'])**2 + (best_rainfall-row['rainfall'])**2


        for c in crop_names:
          df_crop = df[['N','P','K','temperature','humidity','ph','rainfall']].loc[df['label']==c]
          df_crop['check'] = df_crop.apply(checking, axis=1)
          fitness_values.append(np.sum(df_crop['check']/100))
        x = list(zip(crop_names,fitness_values))
        min_index2 = fitness_values.index(np.min(fitness_values))
        crop_with_min_fitness = list(x)[min_index2][0]
        y_pred += [crop_with_min_fitness]
    #print(y_true)
    #print(y_pred)
    mismatches = [(true, pred) for true, pred in zip(y_true, y_pred) if true != pred]
    #print(f"Number of mismatches: {len(mismatches)}")
    #print("Mismatches:", mismatches)
    
    from sklearn.metrics import classification_report
    #print(classification_report(y_true, y_pred))
    # Generate the classification report
    report = classification_report(y_true, y_pred, output_dict=True)
    # Extract recall scores and find the crop with the highest recall
    recalls = {key: value['recall'] for key, value in report.items() if isinstance(value, dict)}
    highest_recall_crop = max(recalls, key=recalls.get)
    # Print the crop with the highest recall score
    #print(f"The predicted crop is: {highest_recall_crop}")
    return highest_recall_crop