

#mean squared error 
def wrongness(forecast, actual):
    
    score=0
    for i in range(0,len(forecast)):
        score+=(forecast[i]-actual[i])*(forecast[i]-actual[i])
    score=score/len(forecast)
    return score