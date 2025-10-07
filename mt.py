#region load packages
# import nltk

# # Download the punkt tokenizer
# nltk.download('punkt_tab')
#endregion
import time
from easynmt import EasyNMT

model = EasyNMT('opus-mt')
# model = EasyNMT('mbart50_m2m')
# model = EasyNMT('m2m_100_418M')
# model = EasyNMT('m2m_100_1.2B')

file_path = '/mnt/storage/Code/mt/data/1000/translations_1000.tok'
# file_path = 'data/translations_20_000_mt_step1_fr.tok'

# Read all lines from the original file
with open(file_path, 'r') as file:
    sentences = file.readlines()

start = time.time()
# new_data = model.translate(sentences, target_lang='fr', source_lang='en')
new_data = model.translate(sentences, target_lang='en', source_lang='fr', batch_size=1)
end = time.time()
print(f'Time taken: {end - start:.2f}s')

# # Path to the new file
# # new_file_path = 'data/translations_20_000_mt_step1_fr.tok'
# new_file_path = 'data/translations_20_000_mt_step2_en.tok'

# # Write the samples to the new file
# with open(new_file_path, 'w') as new_file:
#     new_file.writelines(new_data)