import os
import glob
import spacy
import re

nlp = spacy.load("en_core_web_sm")

dist_dict = {}
list_all_tokens = []
list_pos_tags = []
list_unique_tokens = []

def dist_from_root(tok):
    count = 0
    while tok.dep_ != 'ROOT':
        tok = tok.head
        count += 1
    return count

def summed_dist_for_sent_length(sum_dist, sent_length):
    if sent_length not in dist_dict:
        dist_dict[sent_length] = []
    dist_dict[sent_length].append(sum_dist)

def summed_dist(sent):
    doc = nlp(sent)
    total_count = 0

    for token in doc:
        total_count += dist_from_root(token)

    sent_len = len(sent.split())

    summed_dist_for_sent_length(total_count, sent_len)

def collect_all_unique_tokens(sent):
    doc = nlp(sent)
    for token in doc:
        list_all_tokens.append(token)
        list_pos_tags.append(token.pos_)
        if token.lemma_ not in list_unique_tokens:
            list_unique_tokens.append(token.lemma_)

uni_cohesive_markers = ["because", "besides", "but", "consequently", "despite", "except", "further", "furthermore", "hence", "however", "instead", "maybe", "moreover", "nevertheless", "otherwise",  "since", "so", "therefore",  "though", "thus",  "yet", "concerning"]
bi_cohesive_markers = [["as","for"], ["as","to"], ["even", "if"], ["even","though"], ["in", "addition"], ["in","conclusion"], ["in","spite"], ["referring","to"], ["the", "former"], ["the", "latter"], ["this", "implies"]]
tri_cohesive_markers = [["in","other","words"], ["is","to","say"], ["on","account","of"], ["on","the","contrary"], ["with","reference","to"], ["with","regard","to"]]
quat_cohesive_markers = ["on","the","other","hand"]

main_dir = "/mnt/storage/Code/mt/data/1000"

# Use glob to find all .txt and .tok files recursively
txt_files = glob.glob(os.path.join(main_dir, '**/*.txt'), recursive=True)
tok_files = glob.glob(os.path.join(main_dir, '**/*.tok'), recursive=True)

# Combine the lists
all_files = txt_files + tok_files

# print(all_files)
for data in all_files:
    if "opus" not in data:
        continue
    reader = open(data, 'r')

    print("File: ", data)

    # count = 0

    # count = 0
    while True:
        line = reader.readline()
        if not line:
            break
        line = re.sub(r"\s([?.!',](?:\s|$))", r'\1', line)
        collect_all_unique_tokens(line)

        try:
            summed_dist(line)
        except:
            print("An exception occurred")


    count_cohesive = 0
    for word in list_all_tokens:
        if str(word).lower() in uni_cohesive_markers:
            count_cohesive += 1

    first_word = str(list_all_tokens[0]).lower()
    for word in list_all_tokens[1:]:
        bigram = []
        bigram.append(first_word)
        second_word = str(word).lower()
        bigram.append(second_word)
    if bigram in bi_cohesive_markers:
        count_cohesive += 1
    first_word = second_word

    first_word = str(list_all_tokens[0]).lower()
    second_word = str(list_all_tokens[1]).lower()
    for word in list_all_tokens[2:]:
        trigram = []
        trigram.append(first_word)
        trigram.append(second_word)
        third_word = str(word).lower()
        trigram.append(third_word)
    if trigram in tri_cohesive_markers:
        count_cohesive += 1
    first_word = second_word
    second_word = third_word

    first_word = str(list_all_tokens[0]).lower()
    second_word = str(list_all_tokens[1]).lower()
    third_word = str(list_all_tokens[2]).lower()
    for word in list_all_tokens[3:]:
        quatgram = []
        quatgram.append(first_word)
        quatgram.append(second_word)
        quatgram.append(third_word)
        fourth_word = str(word).lower()
        quatgram.append(fourth_word)
    if quatgram == quat_cohesive_markers:
        count_cohesive += 1
    first_word = second_word
    second_word = third_word
    third_word = fourth_word

    print("COHESIVE MARKERS:   " , count_cohesive)

    ttr = len(list_unique_tokens) / len(list_all_tokens) # lexical richness / type-to-token ratio (TTR): dividing the number of unique (lemmatized) tokens by the total number of tokens
    print("TTR:                ", ttr)

    pos_counts = {}

    for i in list_pos_tags:
        pos_counts[i] = pos_counts.get(i, 0) + 1

        pos_sort = sorted(pos_counts.items(), key=lambda x: x[0])

    with open(f'/mnt/storage/Code/mt/pos/{data.split("/")[-1].replace(".tok", "").replace(".txt", "")}_pos_counts.txt', 'w') as pf:
        for pos,num in pos_sort:
            out = str(pos) + "," + str(num)
            pf.write(out)
            pf.write("\n")

    pf.close()
