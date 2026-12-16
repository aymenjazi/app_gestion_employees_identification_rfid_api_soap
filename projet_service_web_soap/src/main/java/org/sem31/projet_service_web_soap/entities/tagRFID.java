package org.sem31.projet_service_web_soap.entities;
import jakarta.persistence.Column;
import jakarta.persistence.Entity;
import jakarta.persistence.GeneratedValue;
import jakarta.persistence.GenerationType;
import jakarta.persistence.Id;
import jakarta.persistence.OneToOne;
import jakarta.persistence.Table;
import jakarta.xml.bind.annotation.XmlAccessType;
import jakarta.xml.bind.annotation.XmlAccessorType;
import jakarta.xml.bind.annotation.XmlTransient;

@Entity
@Table(name="tagRFID")
@XmlAccessorType(XmlAccessType.FIELD)
public class tagRFID {
	@Id
	@GeneratedValue(strategy=GenerationType.IDENTITY)
	private int id;
	@Column(name="tag",nullable=false,length=100)
	private String tag;
	@OneToOne(mappedBy="tag")
	@XmlTransient
	private employee emp;
	
	public int getId() {
		return id;
	}
	public void setId(int id) {
		this.id = id;
	}
	public String getTag() {
		return tag;
	}
	public void setTag(String tag) {
		this.tag = tag;
	}
	public employee getEmp() {
		return emp;
	}
	public void setEmp(employee emp) {
		this.emp = emp;
	}
	
}
