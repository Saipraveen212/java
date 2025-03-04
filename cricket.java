package oops;
class cricket {
	private String cricketername;
	private int score;
	public void set(String cricketername,int score)
	{
		this.cricketername=cricketername;
		this.score=score;
	}
	public String getcricketername()
	{
		return cricketername;
	}
	public int getscore()
	{
		return score;
	}

	public static void main(String[] args) {
		cricket c=new cricket();
		c.set("VIRAT KOHLI", 75);
		System.out.println("Worlds no 1 batsmen is :"+c.getcricketername());
		System.out.println("Century number is :"+c.getscore());
		
		
		
	}
	
		
}


