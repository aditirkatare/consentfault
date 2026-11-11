import argparse,json
from .experiment import Config,run

def main():
    p=argparse.ArgumentParser(); p.add_argument('--config',default='experiments/main.json'); p.add_argument('--out',default='results/main')
    a=p.parse_args()
    with open(a.config) as f: c=Config(**json.load(f))
    print(json.dumps(run(c,a.out),indent=2))
if __name__=='__main__': main()
