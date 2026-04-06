score=float(input('nhập vào điểm: '))
print('kiểu score',type(score))
if score >= 8.5 :
    print('học sinh giỏi')
elif score >=7 :
    print('học sinh khá')
elif score >=0 :
    print('học sinh trung bình')
else :
    print(' điểm không thể là số âm')