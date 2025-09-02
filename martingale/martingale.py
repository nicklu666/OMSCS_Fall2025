""""""  		  	   		 	 	 		  		  		    	 		 		   		 		  
"""Assess a betting strategy.  		  	   		 	 	 		  		  		    	 		 		   		 		  
  		  	   		 	 	 		  		  		    	 		 		   		 		  
Copyright 2018, Georgia Institute of Technology (Georgia Tech)  		  	   		 	 	 		  		  		    	 		 		   		 		  
Atlanta, Georgia 30332  		  	   		 	 	 		  		  		    	 		 		   		 		  
All Rights Reserved  		  	   		 	 	 		  		  		    	 		 		   		 		  
  		  	   		 	 	 		  		  		    	 		 		   		 		  
Template code for CS 4646/7646  		  	   		 	 	 		  		  		    	 		 		   		 		  
  		  	   		 	 	 		  		  		    	 		 		   		 		  
Georgia Tech asserts copyright ownership of this template and all derivative  		  	   		 	 	 		  		  		    	 		 		   		 		  
works, including solutions to the projects assigned in this course. Students  		  	   		 	 	 		  		  		    	 		 		   		 		  
and other users of this template code are advised not to share it with others  		  	   		 	 	 		  		  		    	 		 		   		 		  
or to make it available on publicly viewable websites including repositories  		  	   		 	 	 		  		  		    	 		 		   		 		  
such as github and gitlab.  This copyright statement should not be removed  		  	   		 	 	 		  		  		    	 		 		   		 		  
or edited.  		  	   		 	 	 		  		  		    	 		 		   		 		  
  		  	   		 	 	 		  		  		    	 		 		   		 		  
We do grant permission to share solutions privately with non-students such  		  	   		 	 	 		  		  		    	 		 		   		 		  
as potential employers. However, sharing with other current or future  		  	   		 	 	 		  		  		    	 		 		   		 		  
students of CS 7646 is prohibited and subject to being investigated as a  		  	   		 	 	 		  		  		    	 		 		   		 		  
GT honor code violation.  		  	   		 	 	 		  		  		    	 		 		   		 		  
  		  	   		 	 	 		  		  		    	 		 		   		 		  
-----do not edit anything above this line---  		  	   		 	 	 		  		  		    	 		 		   		 		  
  		  	   		 	 	 		  		  		    	 		 		   		 		  
Student Name: Tucker Balch (replace with your name)  		  	   		 	 	 		  		  		    	 		 		   		 		  
GT User ID: tb34 (replace with your User ID)  		  	   		 	 	 		  		  		    	 		 		   		 		  
GT ID: 900897987 (replace with your GT ID)  		  	   		 	 	 		  		  		    	 		 		   		 		  
"""  		  	   		 	 	 		  		  		    	 		 		   		 		  
  		  	   		 	 	 		  		  		    	 		 		   		 		  
import numpy as np  		  	   		 	 	 		  		  		    	 		 		   		 		  
import matplotlib.pyplot as plt  		  	   		 	 	 		  		  		    	 		 		   		 		  
  		  	   		 	 	 		  		  		    	 		 		   		 		  
def author():  		  	   		 	 	 		  		  		    	 		 		   		 		  
    """  		  	   		 	 	 		  		  		    	 		 		   		 		  
    :return: The GT username of the student  		  	   		 	 	 		  		  		    	 		 		   		 		  
    :rtype: str  		  	   		 	 	 		  		  		    	 		 		   		 		  
    """  		  	   		 	 	 		  		  		    	 		 		   		 		  
    return "ylu468"  # replace tb34 with your Georgia Tech username.  		  	   		 	 	 		  		  		    	 		 		   		 		  
  		  	   		 	 	 		  		  		    	 		 		   		 		  
def study_group():
    
    """
    : A comma separated string of GT_Name of each member of your study group
    : Example: "gburdell3, jdoe77, tbalch7" or "gburdell3" if a single individual working alone
    : rtype: str
    """
    return "ylu468"  # replace with your study group GT user IDs, No study group, leave it as my own ID


def gtid():  		  	   		 	 	 		  		  		    	 		 		   		 		  
    """  		  	   		 	 	 		  		  		    	 		 		   		 		  
    :return: The GT ID of the student  		  	   		 	 	 		  		  		    	 		 		   		 		  
    :rtype: int  		  	   		 	 	 		  		  		    	 		 		   		 		  
    """  		  	   		 	 	 		  		  		    	 		 		   		 		  
    return 903394016  # replace with your GT ID number  		  	   		 	 	 		  		  		    	 		 		   		 		  
  		  	   		 	 	 		  		  		    	 		 		   		 		  
  		  	   		 	 	 		  		  		    	 		 		   		 		  
def get_spin_result(win_prob):  		  	   		 	 	 		  		  		    	 		 		   		 		  
    """  		  	   		 	 	 		  		  		    	 		 		   		 		  
    Given a win probability between 0 and 1, the function returns whether the probability will result in a win.  		  	   		 	 	 		  		  		    	 		 		   		 		  
  		  	   		 	 	 		  		  		    	 		 		   		 		  
    :param win_prob: The probability of winning  		  	   		 	 	 		  		  		    	 		 		   		 		  
    :type win_prob: float  		  	   		 	 	 		  		  		    	 		 		   		 		  
    :return: The result of the spin.  		  	   		 	 	 		  		  		    	 		 		   		 		  
    :rtype: bool  		  	   		 	 	 		  		  		    	 		 		   		 		  
    """  		  	   		 	 	 		  		  		    	 		 		   		 		  
    result = False  		  	   		 	 	 		  		  		    	 		 		   		 		  
    if np.random.random() <= win_prob:  		  	   		 	 	 		  		  		    	 		 		   		 		  
        result = True  		  	   		 	 	 		  		  		    	 		 		   		 		  
    return result  		  	   		 	 	 		  		  		    	 		 		   		 		  
  		  	   		 	 	 		  		  		    	 		 		   		 		  
  		  	   		 	 	 		  		  		    	 		 		   		 		  
def test_code():  		  	   		 	 	 		  		  		    	 		 		   		 		  
    """  		  	   		 	 	 		  		  		    	 		 		   		 		  
    Method to test your code  		  	   		 	 	 		  		  		    	 		 		   		 		  
    """  		  	   		 	 	 		  		  		    	 		 		   		 		  
    win_prob = 0.60  # set appropriately to the probability of a win  		  	   		 	 	 		  		  		    	 		 		   		 		  
    np.random.seed(gtid())  # do this only once  		  	   		 	 	 		  		  		    	 		 		   		 		  
    print(get_spin_result(win_prob))  # test the roulette spin  		  	   		 	 	 		  		  		    	 		 		   		 		  
    # add your code here to implement the experiments  		  	   		 	 	 		  		  		    	 		 		   		 		  
  	
    ## Experiment 1 #######
    #---Parameters---#
    episodes = 10 ## number of episodes to run	
    max_spins = 1000 ## max number of spins per episode 
    winnings_goal = 80 ## stop when reach $80	 	 		  		  		    	 		 		   		 		  
    #---Figure 1 requirements---#
    plt.figure(figsize=(5.5, 5))
    plt.title('Figure 1 - 10 episodes')
    plt.xlabel('spins')
    plt.ylabel('winnings')
    plt.xlim(0, 300)
    plt.ylim(-256, 100)
    plt.grid(True)
    #--Main Simulation----#
    for i in range(episodes):
        winnings = np.array([0]) ## store the winnings after each spin into an array
        episode_winnings = 0 ##initial winning is $0
        while episode_winnings < 80 and np.size(winnings) < 1001:
            won = False
            bet_amount = 1
            while not won and np.size(winnings) < 1001:
                won = get_spin_result(win_prob)
                if won == True:
                    episode_winnings = episode_winnings + bet_amount
                else:
                    episode_winnings = episode_winnings - bet_amount
                    bet_amount = bet_amount * 2
                winnings = np.append(winnings, episode_winnings)
        ## Pad the remaining spins with the final winnings to make all episodes of equal length    
        if np.size(winnings) < 1001:  
            #winnings[-1] = 80
            winnings = np.append(winnings, [winnings[-1]] * (1001 - np.size(winnings))) 
        plt.plot(winnings[:301], label = 'Episode {}'.format(i+1))
    
    #### Plot Figure 1 #######	
    plt.legend()
    plt.savefig('Figure_1.png')   		
    plt.close()
    
    ## Figure 2 parameter #######
    episodes = 1000
    all_winnings = []
    ## Figure parameters ###
    plt.title('Figure 2 - 1000 episodes mean')
    plt.xlabel('spins')
    plt.ylabel('winnings')
    plt.xlim(0, 300)
    plt.ylim(-256, 100)
    plt.grid(True)
    # Main Simulation #
    for i in range(1000):
        winnings = np.array([0]) ## store the winnings after each spin into an array
        episode_winnings = 0
        while episode_winnings < 80 and np.size(winnings) < 1001:
            won = False
            bet_amount = 1
            while not won and np.size(winnings) < 1001:
                won = get_spin_result(win_prob)
                if won == True:
                    episode_winnings = episode_winnings + bet_amount
                else:
                    episode_winnings = episode_winnings - bet_amount
                    bet_amount = bet_amount * 2
                winnings = np.append(winnings, episode_winnings)
        if np.size(winnings) < 1001:
            winnings[-1] = 80
            winnings = np.append(winnings, [80 for x in range(1001-np.size(winnings))])
        all_winnings.append(winnings)
    all_winnings = np.array(all_winnings)
    win_mean = np.mean(all_winnings, axis=0)
    win_std = np.std(all_winnings, axis=0, ddof=1)
    win_mean_pos_std = np.add(win_mean, win_std)
    win_mean_neg_std = np.subtract(win_mean, win_std)
    # --- Plot Figure 2 --- #
    plt.plot(win_mean[:301], 'b-', label='mean')
    plt.plot(win_mean_pos_std[:301], 'g-', label='mean+stdev')
    plt.plot(win_mean_neg_std[:301], 'r-', label='mean-stdev')
    plt.legend()
    plt.savefig('Figure_2.png')
    plt.close 

    ### Figure 3 #######
    # Calculatio #
    win_median = np.median(all_winnings, axis=0)
    win_median_pos_std = np.add(win_median, win_std)
    win_median_neg_std = np.subtract(win_median, win_std)
    #-- plot figure 3 --#
    plt.figure(figsize=(5.5, 5))
    plt.title('Figure 3 - 1000 episodes median')
    plt.xlabel('spins')
    plt.ylabel('winnings')
    plt.xlim(0, 300)
    plt.ylim(-256, 100)
    plt.grid(True)
    plt.plot(win_median[:301], 'b-', label='median')
    plt.plot(win_median_pos_std[:301], 'g-', label='median+stdev')
    plt.plot(win_median_neg_std[:301], 'r-', label='median-stdev')
    plt.legend()
    plt.savefig('Figure_3.png')
    plt.close

    #####################
    # Experiment 2
    ######################
    # Parameters #
    Bankroll = 256
    episodes = 1000
    all_winnings_realistic = []
    # Figure parameters #
    plt.figure(figsize=(5.5, 5))
    plt.title('Figure 4 - 1000 episodes mean (256 bankroll)')
    plt.xlabel('spins')
    plt.ylabel('winnings')
    plt.xlim(0, 300)
    plt.ylim(-256, 100)
    plt.grid(True)

    for i in range(episodes):
        winnings = np.array([0])
        episode_winnings = 0
        while episode_winnings > -256 and episode_winnings < 80 and np.size(winnings) < 1001:
            won = False
            bet_amount = 1
            while not won and episode_winnings > -256 and np.size(winnings) < 1001:
                won = get_spin_result(win_prob)
                bet_amount = min(bet_amount, 256+episode_winnings)
                if won == True:
                    episode_winnings = episode_winnings + bet_amount
                else:
                    episode_winnings = episode_winnings - bet_amount
                    bet_amount = bet_amount * 2
                winnings = np.append(winnings, episode_winnings)
        # Pad the remaining spins to ensure all arrays have the same length
        if np.size(winnings) < 1001:
            if episode_winnings <= -256:
                winnings = np.append(winnings, [-256 for x in range(1001 - np.size(winnings))])
            else:
                winnings = np.append(winnings, [80 for x in range(1001 - np.size(winnings))])
        all_winnings_realistic.append(winnings)
    all_winnings_realistic= np.array(all_winnings_realistic)
    ### Q 3.4 calculation##
    success_count = np.sum(all_winnings_realistic[:, -1] == 80)
    print(f"Number of successful episodes (reached $80 goal): {success_count}")
    #######
    win_mean = np.mean(all_winnings_realistic, axis=0)
    win_std = np.std(all_winnings_realistic, axis=0, ddof=1)
    win_mean_pos_std = np.add(win_mean, win_std)
    win_mean_neg_std = np.subtract(win_mean, win_std)
    ##### Plot Figure 4 #######
    plt.plot(win_mean[:301], 'b-', label='mean')
    plt.plot(win_mean_pos_std[:301], 'g-', label='mean+stdev')
    plt.plot(win_mean_neg_std[:301], 'r-', label='mean-stdev')
    plt.legend()
    plt.savefig('Figure_4.png')
    plt.close()    

    # Figure 5
    # Calculation #
    win_median = np.median(all_winnings_realistic, axis=0)
    win_median_pos_std = np.add(win_median, win_std)
    win_median_neg_std = np.subtract(win_median, win_std)
    #-- plot figure 5 --#
    plt.figure(figsize=(5.5, 5))
    plt.title('Figure 5 - 1000 episodes median (256 bankroll)')
    plt.xlabel('spins')
    plt.ylabel('winnings')
    plt.xlim(0, 300)
    plt.ylim(-256, 100)
    plt.grid(True)
    plt.plot(win_median[:301], 'b-', label='median')
    plt.plot(win_median_pos_std[:301], 'g-', label='median+stdev')
    plt.plot(win_median_neg_std[:301], 'r-', label='median-stdev')
    plt.legend()
    plt.savefig('Figure_5.png')

    plt.close()              
               		 	 	 		  		  		    	 		 		   		 		  
if __name__ == "__main__":  		  	   		 	 	 		  		  		    	 		 		   		 		  
    test_code()
