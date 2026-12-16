package org.sem31.projet_service_web_soap.entities;



import java.util.List;

import jakarta.persistence.Column;
import jakarta.persistence.Entity;
import jakarta.persistence.GeneratedValue;
import jakarta.persistence.GenerationType;
import jakarta.persistence.Id;
import jakarta.persistence.JoinColumn;
import jakarta.persistence.OneToMany;
import jakarta.persistence.OneToOne;
import jakarta.persistence.PrePersist;
import jakarta.persistence.Table;
import jakarta.xml.bind.annotation.XmlAccessType;
import jakarta.xml.bind.annotation.XmlAccessorType;
import jakarta.xml.bind.annotation.XmlTransient;

@Entity
@Table(name="employee")
@XmlAccessorType(XmlAccessType.FIELD)
public class employee {
	@Id
	@GeneratedValue(strategy=GenerationType.IDENTITY)
	private int id;
	@Column(name="nom",nullable=false)
	private String nom;
	@Column(name="prenom",nullable=false)
	private String prenom;
	@Column(name="email",nullable=false)
	private String email;
	@Column(name="tel",nullable=false)
	private int tel;
	@Column(name="password",nullable=false)
	private String password;
	@Column(name="etat_actif",nullable=false)
	private boolean etatActif;
	@OneToOne()
	@JoinColumn(name="tag_id",nullable=false)
	private tagRFID tag;
	@OneToMany(mappedBy="emp")
	@XmlTransient
	private List<showup> showups;

	public List<showup> getShowups() {
		return showups;
	}
	public void setShowups(List<showup> showups) {
		this.showups = showups;
	}
	public int getId() {
		return id;
	}
	/*public void setId(int id) {
		this.id = id;
	}*/
	public String getNom() {
		return nom;
	}
	public void setNom(String nom) {
		this.nom = nom;
	}
	public String getPrenom() {
		return prenom;
	}
	public void setPrenom(String prenom) {
		this.prenom = prenom;
	}
	public String getEmail() {
		return email;
	}
	public void setEmail(String email) {
		this.email = email;
	}
	public int getTel() {
		return tel;
	}
	public void setTel(int tel) {
		this.tel = tel;
	}
	public String getPassword() {
		return password;
	}
	public void setPassword(String password) {
		this.password = password;
	}
	public tagRFID getTag() {
		return tag;
	}
	public void setTag(tagRFID tag) {
		this.tag = tag;
	}
	public boolean isEtatActif() {
		return etatActif;
	}
	public void setEtatActif(boolean etatActif) {
		this.etatActif = etatActif;
	}
	@PrePersist
	public void onCreate() {setEtatActif(true);}
	

}

