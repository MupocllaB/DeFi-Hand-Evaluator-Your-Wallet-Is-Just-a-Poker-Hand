import argparse, pandas as pd, numpy as np

def classify(token):
    t = token.lower()
    if any(x in t for x in ['usdt','usdc','dai','usdx']):
        return 'stable'
    if any(x in t for x in ['btc','eth','sol','avax']):
        return 'bluechip'
    if any(x in t for x in ['pepe','doge','shib','floki']):
        return 'meme'
    return 'other'

def score_portfolio(df):
    cats = df['token'].apply(classify)
    counts = cats.value_counts(normalize=True)
    stable = counts.get('stable',0)
    blue = counts.get('bluechip',0)
    meme = counts.get('meme',0)
    other = counts.get('other',0)
    diversification = 1 - (counts**2).sum()
    base_score = (stable*0.3 + blue*0.4 + diversification*0.3)*100
    base_score = min(100, round(base_score,2))
    return base_score, cats

def interpret(score):
    if score>85: return 'Royal Flush 👑'
    if score>70: return 'Straight Flush 💧'
    if score>55: return 'Full House 🏠'
    if score>40: return 'Bluff Attempt 🃏'
    return 'Fold 🫣'

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--data', required=True)
    args = p.parse_args()
    df = pd.read_csv(args.data)
    score, cats = score_portfolio(df)
    print(f'Portfolio score: {score}/100')
    print('Hand:', interpret(score))
    df['category']=cats
    df.to_csv('outputs/hand_analysis.csv', index=False)

if __name__ == "__main__":
    main()
