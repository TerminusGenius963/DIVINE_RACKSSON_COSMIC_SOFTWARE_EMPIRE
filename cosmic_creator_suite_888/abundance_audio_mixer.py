# abundance_audio_mixer.py - merge frequencies and tracks
def mix_tracks(track_list, frequency=888.0):
    return {'status':'mixed','tracks':len(track_list),'frequency':frequency}
