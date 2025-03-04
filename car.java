package oops;

public class car 
{
	private  String model;
	private int year;
	private int price;
	public void Set(String model,int year,int price)
	{
		this.model=model;
		this.year=year;
		this.price=price;
	}
	public String   getmodel()
	{
		return model;
	}
	public int getyear()
	{
		return year;
	}
	public int getprice()
	{
		return price;
	}
	
	public static void main(String[] args) 
	{
         car c=new car();
         c.Set("BMW", 1980, 20000000);
         System.out.println(c.getmodel());
         System.out.println(c.getyear());
         System.out.println(c.getprice());
	}

}
