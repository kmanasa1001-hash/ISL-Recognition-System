import argparse, numpy as np, torch
from torch import nn
from torch.utils.data import TensorDataset, DataLoader
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import classification_report
from app.services.model import SignLSTM

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--data",required=True); p.add_argument("--output",required=True)
    p.add_argument("--epochs",type=int,default=35); args=p.parse_args()
    d=np.load(args.data,allow_pickle=True); X=d["X"].astype("float32"); y=d["y"].astype(str)
    enc=LabelEncoder(); yi=enc.fit_transform(y)
    if len(enc.classes_)<2: raise SystemExit("Need at least two sign classes.")
    # For a research-grade result, replace this random split with signer-independent split metadata.
    Xtr,Xte,ytr,yte=train_test_split(X,yi,test_size=0.2,random_state=42,stratify=yi)
    train=DataLoader(TensorDataset(torch.tensor(Xtr),torch.tensor(ytr)),batch_size=16,shuffle=True)
    model=SignLSTM(classes=len(enc.classes_)); opt=torch.optim.AdamW(model.parameters(),lr=1e-3)
    loss_fn=nn.CrossEntropyLoss()
    for epoch in range(args.epochs):
        model.train(); total=0
        for xb,yb in train:
            opt.zero_grad(); loss=loss_fn(model(xb),yb); loss.backward()
            opt.step(); total+=loss.item()
        print(f"epoch {epoch+1}/{args.epochs} loss={total/max(len(train),1):.4f}")
    model.eval()
    with torch.no_grad():
        pred=model(torch.tensor(Xte)).argmax(1).numpy()
    print(classification_report(yte,pred,target_names=enc.classes_,zero_division=0))
    import os
    os.makedirs(os.path.dirname(args.output) or ".",exist_ok=True)
    torch.save({"state_dict":model.state_dict(),"labels":enc.classes_.tolist()},args.output)
    print("Saved model:",args.output)
if __name__=="__main__": main()
