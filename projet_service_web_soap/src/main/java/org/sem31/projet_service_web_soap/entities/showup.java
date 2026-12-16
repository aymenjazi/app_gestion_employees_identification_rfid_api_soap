package org.sem31.projet_service_web_soap.entities;

import java.time.LocalDateTime;

import org.sem31.projet_service_web_soap.configurations.LocalDateTimeAdapter;

import jakarta.persistence.Column;
import jakarta.persistence.Entity;
import jakarta.persistence.GeneratedValue;
import jakarta.persistence.GenerationType;
import jakarta.persistence.Id;
import jakarta.persistence.JoinColumn;
import jakarta.persistence.ManyToOne;
import jakarta.persistence.PrePersist;
import jakarta.persistence.Table;
import jakarta.xml.bind.annotation.XmlAccessType;
import jakarta.xml.bind.annotation.XmlAccessorType;
import jakarta.xml.bind.annotation.adapters.XmlJavaTypeAdapter;

@Entity
@Table(name="showup")
@XmlAccessorType(XmlAccessType.FIELD)
public class showup {
	@Id
	@GeneratedValue(strategy=GenerationType.IDENTITY)
	private int id;
	@Column(name="temps",nullable=false)
	@XmlJavaTypeAdapter(LocalDateTimeAdapter.class)
	private LocalDateTime temps;
	@ManyToOne()
	@JoinColumn(name="employee_id",nullable=false)
	private employee emp;
	@PrePersist
	public void OnCreate() {
		if(temps==null) {
			temps=LocalDateTime.now();
		}
	}
	public int getId() {
		return id;
	}
	public void setId(int id) {
		this.id = id;
	}
	public LocalDateTime getTemps() {
		return temps;
	}
	public void setTemps(LocalDateTime temps) {
		this.temps = temps;
	}
	public employee getEmp() {
		return emp;
	}
	public void setEmp(employee emp) {
		this.emp = emp;
	}
	
}
