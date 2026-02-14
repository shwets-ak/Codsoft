import torch
import torch.nn as nn
import torchvision.models as models
import torchvision.transforms as transforms
from PIL import Image
import os

class Vocabulary:
    def __init__(self):
        self.word2idx = {"<pad>": 0, "<start>": 1, "<end>": 2, "<unk>": 3}
        self.idx2word = {i: w for w, i in self.word2idx.items()}
        self.idx = 4

    def add_word(self, word):
        if word not in self.word2idx:
            self.word2idx[word] = self.idx
            self.idx2word[self.idx] = word
            self.idx += 1

    def __len__(self):
        return len(self.word2idx)


class EncoderCNN(nn.Module):
    def __init__(self, embed_size):
        super(EncoderCNN, self).__init__()
        
        resnet = models.resnet50(weights=models.ResNet50_Weights.DEFAULT)
        modules = list(resnet.children())[:-1]
        self.resnet = nn.Sequential(*modules)
        self.embed = nn.Linear(resnet.fc.in_features, embed_size)
        self.bn = nn.BatchNorm1d(embed_size, momentum=0.01)

    def forward(self, images):
        with torch.no_grad():
            features = self.resnet(images)
        features = features.view(features.size(0), -1)
        features = self.embed(features)
        
        
        if features.size(0) > 1:
            features = self.bn(features)
            
        return features


class DecoderRNN(nn.Module):
    def __init__(self, embed_size, hidden_size, vocab_size, num_layers=1):
        super(DecoderRNN, self).__init__()
        self.embed = nn.Embedding(vocab_size, embed_size)
        self.lstm = nn.LSTM(embed_size, hidden_size, num_layers, batch_first=True)
        self.linear = nn.Linear(hidden_size, vocab_size)

    def forward(self, features, captions):
        
        embeddings = self.embed(captions[:, :-1])
        inputs = torch.cat((features.unsqueeze(1), embeddings), 1)
        hiddens, _ = self.lstm(inputs)
        outputs = self.linear(hiddens)
        return outputs

    def sample(self, features, max_len=10):
        """Greedy search for caption generation"""
        sampled_ids = []
        states = None
        inputs = features.unsqueeze(1)
        for i in range(max_len):
            hiddens, states = self.lstm(inputs, states)
            outputs = self.linear(hiddens.squeeze(1))
            _, predicted = outputs.max(1)
            sampled_ids.append(predicted.item())
            inputs = self.embed(predicted).unsqueeze(1)
        return sampled_ids


def main():
    print("--- Image Captioning System Starting ---")
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print(f"Using device: {device}")


    vocab = Vocabulary()
    for word in ["a", "cat", "is", "sitting", "on", "the", "grass"]:
        vocab.add_word(word)
    vocab_size = len(vocab)

    
    embed_size = 256
    hidden_size = 512
    encoder = EncoderCNN(embed_size).to(device)
    decoder = DecoderRNN(embed_size, hidden_size, vocab_size).to(device)

    
    criterion = nn.CrossEntropyLoss()
    optimizer = torch.optim.Adam(list(decoder.parameters()) + list(encoder.embed.parameters()), lr=0.001)

    
    print("Training the model on dummy patterns...")
    dummy_img = torch.randn(2, 3, 224, 224).to(device)
    
    dummy_caption = torch.tensor([[1, 4, 5, 7, 8, 9, 10, 2], 
                                  [1, 4, 5, 7, 8, 9, 10, 2]]).to(device) 

    encoder.train()
    decoder.train()

    for epoch in range(100):
        optimizer.zero_grad()
        features = encoder(dummy_img)
        outputs = decoder(features, dummy_caption)
        
        
        loss = criterion(outputs.view(-1, vocab_size), dummy_caption.view(-1))
        loss.backward()
        optimizer.step()
        
        if (epoch+1) % 20 == 0:
            print(f"Epoch [{epoch+1}/100], Loss: {loss.item():.4f}")

    
    print("\n--- Generating Caption for a Test Image ---")
    encoder.eval()
    decoder.eval()
    
    
    test_img = torch.randn(1, 3, 224, 224).to(device)
    
    with torch.no_grad():
        test_features = encoder(test_img)
        sampled_ids = decoder.sample(test_features)
    
    
    result = []
    for idx in sampled_ids:
        word = vocab.idx2word[idx]
        if word == "<end>": break
        if word != "<pad>" and word != "<start>":
            result.append(word)
    
    print("Final Output:", " ".join(result))
    print("------------------------------------------")

if __name__ == "__main__":
    main()