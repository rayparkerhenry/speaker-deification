import json
from datetime import datetime, timedelta
from extract_names import NerPipeline, extract_names

ner_pipe = NerPipeline().pipeline

def process_transcript(transcript:dict, start_time:datetime=None) -> list:
    speaker_names = {}
    speech_list = []

    for phrase in transcript["phrases"]:
        if phrase["speaker"] not in speaker_names:
            potential_names = extract_names(ner_pipe(phrase["text"]))
            if len(potential_names) > 0:
                speaker_names[phrase["speaker"]] = potential_names[0]

        if start_time:
            timestamp = start_time + timedelta(milliseconds=phrase["offsetMilliseconds"])
        else:
            timestamp = phrase["offsetMilliseconds"]
        
        speech_list.append({
            # "speaker_id": phrase["speaker"], 
            "name": speaker_names[phrase["speaker"]] if phrase["speaker"] in speaker_names else "Not recognized",
            "text": phrase["text"],
            "ts": timestamp
        }) 
    return speech_list

if __name__ == "__main__":
    with open("output/test.json", "r") as f:
        transcript = json.load(f)
    print(process_transcript(transcript))