package oops;
class animal
{
	void sound()
	{
		System.out.println("animal makes sound ");
	}
	
}
public class dog extends animal
{
	void bark()
	{
		System.out.println("dog barks");
	}


	public static void main(String[] args) 
	{
		dog d=new dog();
		d.sound();
		d.bark();
		
	}
}




