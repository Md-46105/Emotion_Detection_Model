# The Emotion Detection Model

## Intro

This is my emotion detection model. Basically, what it does is detect what emotion you're feeling from nine different emotions. These include:
1. angry
2. contempt
3. disgust
4. fear
5. happy
6. natural
7. sad
8. sleepy
9. surprised

The model will be detecting which emotion you may be feeling based on the emotions listed above. 

If you would like to try it out, then open the following link: https://md-46105.github.io/Emotion_Detection_Model/website/

Keep in mind, this model will be running on whichever device you are currently using. So, ideally, it would be preferable to use this with a computer rather than a phone.

## How this works
So, I used a yolo model (yolov8n) as my baseline object deteciton model. Then, I trained it on a kaggle dataset called 9 Facial Expressions for YOLO. I trained this on Kaggle for 153 epochs (the free time limit ended then, it was originally supposed to run for 200). I primarly used python for this (and a little bit of yaml to configure the data.yaml file). I like pytorch since it feels more organized, so that's what you'll primarily see throughout this project.

An image of training with kaggle:
![alt text](image.png)

You can also check more about results in runs\detect\ labels.jpg , results.csv , train_batch0.jpg , train_batch1.jpg , train_batch2.jpg. 

Then, I made a website so that this can be run interactively. I customised it css and added more features with javascript. Then, I loaded the model after converting it to the onnx format. Sorry for adding that much blue to the website (its my favorite color and I have it everywhere - kinda childish tbh).

Me in the middle of building my website:
![alt text](image-1.png)

## AI Use

I used ai in a few places. First, for training, it was my first time training on kaggle with the double t4 gpu's (I usually use google colab). So, I used ai to configure some settings and get some recommendations on how to train it faster.
I also used ai to help with the script.js file. I had an initial layout but then asked for help throughout some other stuff. I reviewed and implemented those changes. I also did ask it for more general help with connecting what I had in script.js with index.html and style.css.
Finally, I asked it questions about any debugging issues I was having. For example, it helped me while debugging my main.ipynb file (which I did in kaggle).

## Extra Notes

As you may have noticed, I do have other files that may seem unrelated. This was another model that I did as practice to extend to this one. It's a model that was trained using custom data (my own images) to determine whether or not I was awake or asleep. Unfortunatly, I couldn't make another website for it. This was because it was my own custom data of my own face with no other data to generalize its results to everyone.

Also, I really do appreciate you reading this. I don't know when you may read this, but if you're on winter break (we just finished our first week), then I hope that you're enjoying it so far. If not, then I hope that the new semester and the new year have been going well for you so far. I would appreciate any and all feedback that you give me about this project. Lastly, I hope that you have fun playing around with the model.

### Thank You!