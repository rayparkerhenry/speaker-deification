import re
from transformers import pipeline


class NerPipeline:
    """
    A pipeline for named entity recognition using a pre-trained model.
    """
    def __init__(self) -> None:
        model = './ner_model'
        self.pipeline = pipeline('token-classification', model=model)

def get_clean_str(word_or_name:str) -> str:
    """
    Get the clean name from the text

    Args:
        word_or_name (str): The word or name to clean

    Returns:
        str: The clean word or name
    """
    matches = re.findall(r"\w+", word_or_name.strip())
    return ' '.join(matches)

def extract_names(entities):
    names = []
    prev_end_index = 0
    for entity in entities:
        if entity['entity'] == 'B-PER' or entity['entity'] == 'I-PER':
            if entity['start'] == prev_end_index:
                if len(names) > 0: 
                    names[-1] += get_clean_str(entity['word'])
                else:
                    names.append(get_clean_str(entity['word']))
            elif entity['start'] == prev_end_index+1:
                if len(names) > 0: 
                    names[-1] += ' ' + get_clean_str(entity['word'])
                else:
                    names.append(get_clean_str(entity['word']))
            else:
                names.append(get_clean_str(entity['word']))
            prev_end_index = entity['end']
    return names


if __name__ == '__main__':
    ner_pipe = NerPipeline().pipeline
    text = "My name is John Doe! What is your name?"
    ner_output = ner_pipe(text)
    names = extract_names(ner_output)
    print(names)