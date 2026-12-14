"""Smart Mandi Price Tracker Simulator - sample crop prices, trends, sell signals."""
import random, statistics
random.seed(42)
CROPS={"Wheat":2275,"Paddy":2300,"Soybean":4892,"Maize":2225,"Onion":1450,"Potato":1100}  # Rs/quintal base
MANDIS=["Indore","Ujjain","Ratlam","Dewas"]

def simulate(days=14):
    data={}
    for crop,base in CROPS.items():
        price=base; series=[]
        for _ in range(days):
            price=max(300,price*(1+random.uniform(-0.03,0.035)))
            series.append(round(price))
        data[crop]=series
    return data

def analyse(data):
    for crop,series in data.items():
        change=(series[-1]-series[0])/series[0]*100
        trend="UP" if change>1 else "DOWN" if change<-1 else "FLAT"
        best_day=series.index(max(series))+1
        mandi_prices={m:round(series[-1]*(1+random.uniform(-0.02,0.03))) for m in MANDIS}
        best_mandi=max(mandi_prices,key=mandi_prices.get)
        signal="SELL" if series[-1]>=max(series)*0.98 else "HOLD" if trend=="UP" else "WAIT"
        print(f"{crop:8s} today Rs{series[-1]:>5}/q  14d {change:+5.1f}% [{trend}]  avg Rs{round(statistics.mean(series))}  best day {best_day}  best mandi {best_mandi} (Rs{mandi_prices[best_mandi]})  -> {signal}")

def main():
    print("=== Smart Mandi Price Tracker (simulated sample data) ===")
    analyse(simulate())
    print("\nNote: sample/simulated prices for learning - check Agmarknet for live rates.")

if __name__=="__main__": main()
