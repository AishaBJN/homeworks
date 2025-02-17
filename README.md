# **Submitting Homework via GitHub**  

## **Overview**  
In this course, you will submit your homework using GitHub by making a **pull request (PR)**. Each student will have their own folder in the homework repository to keep their work organized.  

To do this, you will:  
✅ **Fork the homework repository** – This creates a copy of the repository in your GitHub Enterprise account.  
✅ **Connect your local repository to your fork** – This allows you to push your homework to GitHub.  
✅ **Create your personal folder** – This keeps everyone’s work separate.  
✅ **Push your work to GitHub** – This updates your fork with your homework.  
✅ **Submit a pull request** – This sends your homework to us for review.  

---

## **Step 1: Fork the Homework Repository**
A fork is a personal copy of the main repository that you can edit.  

1. In the top-right corner of this repo, click the **“Fork”** button.  
2. This creates a copy of the repository under your own GitHub account.  

---

## **Step 2: Add Your Fork as a Remote in Your Local Git Repository**
Since you already have a local `Homework` folder, we don’t need to clone anything. Instead, we just need to link your local repository to your GitHub fork.  

1. Open a **terminal** or **Git Bash** and navigate to your `Homework` folder:  
   ```sh
   cd SEB/Homework
   ```
2. Add your fork as a remote repository:  
   ```sh
   git remote add origin https://github.com/YOUR-GITHUB-USERNAME/Homework.git
   ```
3. Verify that the remote was added correctly:  
   ```sh
   git remote -v
   ```
   You should see something like this:  
   ```
   origin  https://github.com/YOUR-GITHUB-USERNAME/homework.git (fetch)
   origin  https://github.com/YOUR-GITHUB-USERNAME/homework.git (push)
   ```
   If you see the following then you've added the wrong repo:
   ```
   origin  https://github.com/ENT-SDA-SEB-216-V/homework.git (fetch)
   origin  https://github.com/ENT-SDA-SEB-216-V/homework.git (push)
   ```

---

## **Step 3: Create Your Personal Folder**
To keep the repository organized, each student will have their own folder inside the homework repository.  

1. In your local `Homework` directory, create a folder with **your name**:  
   ```sh
   mkdir Your-Name
   ```
   * Please make sure to write your full name (as you see it in Slack) Remember no spaces!
2. Move your homework files into this folder:  
   ```sh
   mv existing-homework-files Your-Name/
   ```
3. Check that your folder has the correct structure by running:  
   ```sh
   ls
   ```
   You should see a directory with your name inside the `Homework` folder.

---

## **Step 4: Push Your Work to Your Fork**
Now that your homework is in place, you need to **commit** and **push** your changes to your GitHub fork.  

1. **Stage all your changes** (this tells Git which files to include):  
   ```sh
   git add .
   ```
2. **Commit your changes** (this saves your work locally):  
   ```sh
   git commit -m "Completed 'Homework Name' for [Week X]"
   ```
3. **Push your changes to GitHub**:  
   ```sh
   git push -u origin main
   ```

---

## **Step 5: Create a Pull Request (PR)**
Now that your homework is in your GitHub fork, you need to submit it to the main repository.  

1. Go to your forked repository on GitHub (https://github.com/YOUR-GITHUB-USERNAME/homework).  
2. Click on the **"Contribute"** button, then select **"Open pull request"**.  
3. Make sure the pull request is set to merge **your fork’s `main` branch** into **the main homework repository’s `main` branch**.  
4. In the description, write the following:  
   ```
   On a scale from 1 to 5, how comfortable were you with this assignment?
   What was a win you had with this assignment?
   What was a challenge you had with this assignment?
   Is there anything that you'd like some further information on?
   Other stuff on your mind? work with anyone? tell us about it!
   ```
5. Click **"Create pull request"**.  

Your instructor will now review your homework submission! ✅  

---

## **Final Notes**
- If you make a mistake, you can **edit your files**, commit the changes, and push them again. Your pull request will update automatically.  
- You do **not** need to pull changes from the main repository. You only push to your own fork.  
- If you have any issues, ask for help in Slack.  

---
