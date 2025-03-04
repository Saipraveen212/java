package oops;

 class lorry 
 {
	void startengine()
	{
		System.out.println("engine is starting");
		
	}
 }
 class Car1 extends lorry
{
		void driver()
		{
			System.out.println("car is driving");
		}
}
class bus extends Car1{
	void doubleducker()
	{
		System.out.println("pasengers are waiting for bus");
		
	}
	

	public static void main(String[] args) {
		bus b=new bus();
		b.startengine();
		
		
		
	}

}
