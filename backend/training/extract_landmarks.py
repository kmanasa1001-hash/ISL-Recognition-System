import argparse, os, glob
import numpy as np
from app.services.landmarks import video_to_sequence

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--input",required=True); p.add_argument("--output",required=True)
    args=p.parse_args()
    X=[]; y=[]
    for label_dir in sorted(os.listdir(args.input)):
        folder=os.path.join(args.input,label_dir)
        if not os.path.isdir(folder): continue
        for path in glob.glob(os.path.join(folder,"*")):
            try:
                X.append(video_to_sequence(path)); y.append(label_dir)
                print("processed",path)
            except Exception as e: print("skip",path,e)
    if not X: raise SystemExit("No valid videos found.")
    np.savez_compressed(args.output, X=np.stack(X), y=np.asarray(y))
    print("Saved",len(X),"clips; labels:",sorted(set(y)))
if __name__=="__main__": main()
