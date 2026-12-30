from kiwipiepy import Kiwi
import kiwipiepy,time
print(kiwipiepy.__version__)
k=Kiwi()
S=["저는 학교에 가요.","나는 학교에 갔어.","학교에 저는 가요.","저는 학교에서 가요.","저는 학교를 가요.","어제 친구를 만나요.","저는 한국어를 공부해요.","한국어 공부해요.","날씨가 덥어요.","날씨가 더워요.","저는 음악을 듣어요.","저는 음악을 들어요.","할머니가 밥을 먹어요.","할머니께서 진지를 드세요.","저는 커피가 좋아해요.","저는 커피를 좋아해요.","뭐해 ㅋㅋ 밥먹었어?","오늘 넘 피곤하당ㅠㅠ","사과 세 개 주세요.","사과 삼 개 주세요.","저는 학생 이에요.","그건 할 수 있을것 같아요."]
t=time.time()
for s in S: print(s,'=>',' '.join(f"{x.form}/{x.tag}" for x in k.tokenize(s)))
print('ms/sentence',1000*(time.time()-t)/len(S))
