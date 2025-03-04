package oops;

public class prinicples {
	private int id;
	private String name;
	public void setid(int id)
	{
		this.id=id;
	}
	public void getid()
	{
		System.out.println("New Account :"+id);
	}	
	public void setname(String name)
	{
		this.name=name;
	}
	public void getname()
	{
		System.out.println("My friend :"+name);
	}	

	public static void main(String[] args) {
		prinicples p1=new prinicples();
		p1.setid(250254798);
		p1.getid();
		p1.setname("Viond");
		p1.getname();
		
		
		
	}

}
