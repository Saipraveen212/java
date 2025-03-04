package oops;
class parent{
	void chanti()
	{
		System.out.println("My name is chanti");
	}
}
class charan extends parent{
	void deekshu()
	{
		System.out.println("My name is deekshu");
	}
}
class rithik extends parent{
	void ramcharan()
	{
		System.out.println("My name is ram charan ");
	}
}
public class hierarchical {

	public static void main(String[] args) {
		rithik r=new rithik();
		r.ramcharan();
		r.chanti();
		charan c=new charan();
		c.deekshu();
		c.chanti();
		
	}

}
