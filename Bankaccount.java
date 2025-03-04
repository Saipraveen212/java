package oops;

public class Bankaccount {
	private String accountnumber;
	private int balance;
	public void set(String accountnumber,int balance)
	{
		this.accountnumber=accountnumber;
		this.balance=balance;
	}
//	void getaccountnumber()
//	{
//		System.out.println("Account Number :"+accountnumber);
//	}
//	void getbalance()
//	{
//		System.out.println("Account Balance :"+balance);
//	}
	public String getaccountnumber()
	{
		return accountnumber;
	}
	public int getbalance()
	{
		return balance;
	}

	public static void main(String[] args) {
		Bankaccount b1=new Bankaccount();
		b1.set("Sai", 45689);
		System.out.println(b1.getaccountnumber());
		System.out.println(b1.getbalance());
		
	}
	

}
