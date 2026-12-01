from vectors import Vector, Matrix
  
# 1. Ma trận phóng to x gấp 2, y gấp 3 (Bài tập 2)                                                                                                 
scale = Matrix([
    [2, 0],
    [0, -1],
])
p = Vector([3, 4])
print("Scale [1, 1] ->", scale @ p)
  
# 2. So sánh độ giống nhau giữa các từ (Cosine Similarity)
meo = Vector([0.9, 0.8, 0.1])
cho = Vector([0.85, 0.75, 0.1])
laptop = Vector([0.1, 0.2, 0.95])
  
sim_meo_cho = meo.cosine_similarity(cho)
sim_meo_laptop = meo.cosine_similarity(laptop)
print(f"meo vs cho:    {sim_meo_cho:.4f}")                                                                                                         
print(f"meo vs laptop: {sim_meo_laptop:.4f}")                                                                                                      
                                                                                                                                                   
# 3. Hình chiếu (Bài tập 6): chiếu [1, 2, 3] lên [1, 1, 1]                                                                                         
a = Vector([1, 2, 3])
b = Vector([1, 1, 1])
proj = a.project_onto(b)
residual = a - proj                                                                                                                                
print("proj =", proj)                                                                                                                              
print("residual dot b =", round(residual.dot(b), 6))                                                                                               
